from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json, to_date

from pipeline.structs.log import log_schema
from pipeline.constants.kafka import KAFKA_BOOTSTRAP_SERVERS, KAFKA_LOGS_TOPIC_NAME


spark = (
    SparkSession.builder
    .appName("Stream Kafka To Bronze")
    .config("spark.sql.adaptive.enabled", "false")
    .getOrCreate()
)

kafka_df = (
    spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP_SERVERS)
    .option("subscribe", KAFKA_LOGS_TOPIC_NAME)
    .option("startingOffsets", "latest")
    .load()
)

parsed_df = (
    kafka_df
    .select(from_json(col("value").cast("string"), log_schema).alias("data"))
    .select("data.*")
)

flat_df = parsed_df.select(
    col("timestamp"),
    col("version"),
    col("message"),
    col("level"),

    col("http.latency").alias("latency"),
    col("http.request.timestamp").alias("request_timestamp"),
    col("http.request.title").alias("request_title"),
    col("http.request.address").alias("endpoint"),
    col("http.request.method").alias("method"),
    col("http.request.ip").alias("ip"),
    col("http.request.country").alias("country"),
    col("http.request.region").alias("region"),

    col("http.response.timestamp").alias("response_timestamp"),
    col("http.response.title").alias("response_title"),
    col("http.response.status").alias("status")
)

df_http = (
    flat_df
    .filter(col("endpoint").isNotNull() & col("method").isNotNull())
    .withColumn("event_date", to_date(col("request_timestamp")))
)

query = (
    df_http
    .writeStream
    .format("parquet")
    .partitionBy("event_date")
    .option("path", "output/bronze/http")
    .option("checkpointLocation", "output/checkpoints/bronze_http")
    .outputMode("append")
    .trigger(processingTime="30 seconds")
    .start()
)

query.awaitTermination()