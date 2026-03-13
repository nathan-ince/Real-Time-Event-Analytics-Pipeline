from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("View Metrics").getOrCreate()

paths = [
    "output/gold/request_count_per_route",
    "output/gold/request_count_per_route_response_status_code",
    "output/gold/request_count_per_country",
    "output/gold/request_count_per_ip_address",
    "output/gold/request_count_per_response_status_code_series",
    "output/gold/products",
    "output/gold/avg_latency_per_endpoint",
    "output/gold/status_per_endpoint",
    "output/gold/errors_per_endpoint",
    "output/gold/request_count_per_endpoint"
]

for path in paths:
    print(f"\nViewing {path}")

    try:
        df = spark.read.parquet(path)
        df.show(truncate=False)
    except Exception as e:
        print(f"Could not read {path}")
        print(e)

spark.stop()