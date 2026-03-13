"""
The primary focus of this module is a script that runs and displays some PySpark transformations.
"""

import json

from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql.functions import to_timestamp, col, count, sum as spark_sum, avg, round, concat, floor, lit, from_json
from pipeline.structs.log import log_schema
from pipeline.constants.kafka import KAFKA_BOOTSTRAP_SERVERS, KAFKA_LOGS_TOPIC_NAME

from pipeline.constants.paths import SAMPLE_DATA_PATH
from pipeline.constants.request_variant import RequestVariant

spark = SparkSession.builder.appName("Transformation Pipeline").getOrCreate()

kafka_df = (
  spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP_SERVERS)
    .option("subscribe", KAFKA_LOGS_TOPIC_NAME)
    .option("startingOffsets", "earliest")
    .load()
)

df = kafka_df.select(from_json(col("value").cast("string"), log_schema).alias("data")).select("data.*")

flat_df = df.select(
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

df_http = flat_df.filter((col("endpoint").isNotNull()) & (col("method").isNotNull()))

########
# Jack #
########

df_stream = spark.readStream \
  .format("kafka") \
  .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP_SERVERS) \
  .option("subscribe", KAFKA_LOGS_TOPIC_NAME) \
  .option("startingOffsets", "latest") \
  .load()

# Kafka gives key and value as binary, convert to string
df_parsed = df_stream.select(
  col("key").cast("string").alias("key"),
  col("value").cast("string").alias("value"),
  col("topic"),
  col("partition"),
  col("offset"),
  col("timestamp")
)

query = df_parsed.writeStream \
  .format("parquet") \
  .option("path", "output/bronze/store") \
  .option("checkpointLocation", "output/bronze/checkpoint") \
  .outputMode("append") \
  .start()

print("Request Count per Route")
df_request_count_per_route = df_http.groupby("endpoint", "method").agg(
  count("*").alias("count")
)
# df_request_count_per_route.writeStream.format("parquet").option("checkpointLocation", "/tmp/spark_checkpoints/counts") .option("path", "output/request_count_per_route").outputMode("complete").start()

print("Request Count per Route + Response Status Code")
df_response_status_code_per_route = df_http.groupby("endpoint", "method", "status").agg(
  count("*").alias("count")
)
# df_response_status_code_per_route.writeStream.format("parquet").option("checkpointLocation", "/tmp/spark_checkpoints/counts") .option("path", "output/request_count_per_route_response_status_code").outputMode("complete").start()












print("Request Count per Country")
df_request_count_per_country = df_http.groupby("country").agg(
  count("*").alias("count")
)
# df_request_count_per_country.writeStream.format("console").outputMode("complete").option("truncate", "false").start()

print("Request Count per IP Address")
df_request_count_per_ip_address = df_http.groupby("ip").agg(
  count("*").alias("count")
)
# df_request_count_per_ip_address.writeStream.format("console").outputMode("complete").option("truncate", "false").start()

print("Request Count per Response Status Code Series")
df_request_count_per_response_status_code_series = (
  df_http
    .withColumn("series", concat(floor(col("status") / 100), lit("xx")))
    .groupby("series").agg(count("*").alias("count"))
    .orderBy(col("series").asc())
)
# df_request_count_per_response_status_code_series.writeStream.format("console").outputMode("complete").option("truncate", "false").start()

print("Products")
df_products = (
  df_http
    .filter(col("endpoint").startswith(RequestVariant.ViewProductsPage.address))
    .groupby("request_title", "endpoint").agg(
      count("*").alias("number_of_requests")
    )
    .orderBy(col("endpoint").asc(), col("number_of_requests").desc())
)
# df_products.writeStream.format("console").outputMode("complete").option("truncate", "false").start()

##########
# Nathan #
##########

print("Avg Latency per Endpoint")
df_latency_per_endpoint = df_http.groupBy("endpoint").agg(
  round(avg(col("latency"))).cast("int").alias("avg_latency")
)
# df_latency_per_endpoint.writeStream.format("console").outputMode("complete").option("truncate", "false").start()

print("Total Status per Endpoint")
df_status_per_endpoint = df_http.groupBy("endpoint", "status").agg(
  count("*").alias("status_count")
).orderBy(col("endpoint"))
# df_status_per_endpoint.writeStream.format("console").outputMode("complete").option("truncate", "false").start()

print("Total Errors per Endpoint")
df_errors_per_endpoint = df_http.filter(col("status") != 200).groupBy("endpoint", "status").agg(
  count("*").alias("error_count")
).orderBy(col("endpoint"))
# df_errors_per_endpoint.writeStream.format("console").outputMode("complete").option("truncate", "false").start()

print("Request Count per Endpoint")
df_request_count_per_endpoint = df_http.groupBy("endpoint").agg(
  count("*").alias("request_count")
)
# df_request_count_per_endpoint.writeStream.format("console").outputMode("complete").option("truncate", "false").start()


spark.streams.awaitAnyTermination()
