"""
The primary focus of this module is a script that runs and displays some PySpark transformations.
"""

import json

from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql.functions import to_timestamp, col, count, sum as spark_sum, avg, round, concat, floor, lit
from pipeline.structs.log import log_schema

from pipeline.constants.paths import SAMPLE_DATA_PATH
from pipeline.constants.request_variant import RequestVariant

spark = SparkSession.builder.appName("Transformation Pipeline").getOrCreate()

df = spark.read.json(str(SAMPLE_DATA_PATH), log_schema)
df.printSchema()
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

print("Request Count per Route")
df_request_count_per_route = df_http.groupby("endpoint", "method").agg(
  count("*").alias("count")
)
df_request_count_per_route.show(100, truncate=False)

print("Request Count per Route + Response Status Code")
df_response_status_code_per_route = df_http.groupby("endpoint", "method", "status").agg(
  count("*").alias("count")
)
df_response_status_code_per_route.show(100, truncate=False)

print("Request Count per Country")
df_request_count_per_country = df_http.groupby("country").agg(
  count("*").alias("count")
)
df_request_count_per_country.show(100, truncate=False)

print("Request Count per IP Address")
df_request_count_per_ip_address = df_http.groupby("ip").agg(
  count("*").alias("count")
)
df_request_count_per_ip_address.show(200, truncate=False)

print("Request Count per Response Status Code Series")
df_request_count_per_response_status_code_series = (
  df_http
    .withColumn("series", concat(floor(col("status") / 100), lit("xx")))
    .groupby("series").agg(count("*").alias("count"))
    .orderBy(col("series").asc())
)
df_request_count_per_response_status_code_series.show(100, truncate=False)

print("Products")
df_products = (
  df_http
    .filter(col("endpoint").startswith(RequestVariant.ViewProductsPage.address))
    .groupby("request_title", "endpoint").agg(
      count("*").alias("number_of_requests")
    )
    .orderBy(col("endpoint").asc(), col("number_of_requests").desc())
)
df_products.show(1000, truncate=False)

##########
# Nathan #
##########

print("Avg Latency per Endpoint")
df_latency_per_endpoint = df_http.groupBy("endpoint").agg(
  round(avg(col("latency"))).cast("int").alias("avg_latency")
)
df_latency_per_endpoint.show(truncate=False)

print("Total Status per Endpoint")
df_status_per_endpoint = df_http.groupBy("endpoint", "status").agg(
  count("*").alias("status_count")
).orderBy(col("endpoint"))
df_status_per_endpoint.show(100, truncate=False)

print("Total Errors per Endpoint")
df_errors_per_endpoint = df_http.filter(col("status") != 200).groupBy("endpoint", "status").agg(
  count("*").alias("error_count")
).orderBy(col("endpoint"))
df_errors_per_endpoint.show(100, truncate=False)

print("Request Count per Endpoint")
df_request_count_per_endpoint = df_http.groupBy("endpoint").agg(
  count("*").alias("request_count")
)
df_request_count_per_endpoint.show(100, truncate=False)
