"""
The primary focus of this module is a script that runs and displays some PySpark transformations.
"""


from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, avg, round, concat, floor, lit

from pipeline.constants.request_variant import RequestVariant


spark = (
    SparkSession.builder
    .appName("Build Full History Metrics")
    .getOrCreate()
)

bronze_path = "output/bronze/http"

df_http = spark.read.parquet(bronze_path)

print("Request Count per Route")
df_request_count_per_route = (
    df_http.groupBy("endpoint", "method")
    .agg(count("*").alias("count"))
)
df_request_count_per_route.write.mode("overwrite").parquet(
    "output/gold/request_count_per_route"
)

print("Request Count per Route + Response Status Code")
df_response_status_code_per_route = (
    df_http.groupBy("endpoint", "method", "status")
    .agg(count("*").alias("count"))
)
df_response_status_code_per_route.write.mode("overwrite").parquet(
    "output/gold/request_count_per_route_response_status_code"
)

print("Request Count per Country")
df_request_count_per_country = (
    df_http.groupBy("country")
    .agg(count("*").alias("count"))
)
df_request_count_per_country.write.mode("overwrite").parquet(
    "output/gold/request_count_per_country"
)

print("Request Count per IP Address")
df_request_count_per_ip_address = (
    df_http.groupBy("ip")
    .agg(count("*").alias("count"))
)
df_request_count_per_ip_address.write.mode("overwrite").parquet(
    "output/gold/request_count_per_ip_address"
)

print("Request Count per Response Status Code Series")
df_request_count_per_response_status_code_series = (
    df_http
    .withColumn("series", concat(floor(col("status") / 100), lit("xx")))
    .groupBy("series")
    .agg(count("*").alias("count"))
    .orderBy(col("series").asc())
)
df_request_count_per_response_status_code_series.write.mode("overwrite").parquet(
    "output/gold/request_count_per_response_status_code_series"
)

print("Products")
df_products = (
    df_http
    .filter(col("endpoint").startswith(RequestVariant.ViewProductsPage.address))
    .groupBy("request_title", "endpoint")
    .agg(count("*").alias("number_of_requests"))
    .orderBy(col("endpoint").asc(), col("number_of_requests").desc())
)
df_products.write.mode("overwrite").parquet(
    "output/gold/products"
)

print("Avg Latency per Endpoint")
df_latency_per_endpoint = (
    df_http.groupBy("endpoint")
    .agg(round(avg(col("latency"))).cast("int").alias("avg_latency"))
)
df_latency_per_endpoint.write.mode("overwrite").parquet(
    "output/gold/avg_latency_per_endpoint"
)

print("Total Status per Endpoint")
df_status_per_endpoint = (
    df_http.groupBy("endpoint", "status")
    .agg(count("*").alias("status_count"))
    .orderBy(col("endpoint").asc(), col("status").asc())
)
df_status_per_endpoint.write.mode("overwrite").parquet(
    "output/gold/status_per_endpoint"
)

print("Total Errors per Endpoint")
df_errors_per_endpoint = (
    df_http
    .filter(col("status") != 200)
    .groupBy("endpoint", "status")
    .agg(count("*").alias("error_count"))
    .orderBy(col("endpoint").asc(), col("status").asc())
)
df_errors_per_endpoint.write.mode("overwrite").parquet(
    "output/gold/errors_per_endpoint"
)

print("Request Count per Endpoint")
df_request_count_per_endpoint = (
    df_http.groupBy("endpoint")
    .agg(count("*").alias("request_count"))
)
df_request_count_per_endpoint.write.mode("overwrite").parquet(
    "output/gold/request_count_per_endpoint"
)

print("Finished.")
