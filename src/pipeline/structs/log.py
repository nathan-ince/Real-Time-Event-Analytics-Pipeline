"""
The primary focus of this module is to define a PySpark schema for logs.
"""

from pyspark.sql.types import StructType, StructField, TimestampType, StringType, ByteType, ShortType, IntegerType, ArrayType, MapType

# Log Schema (superset)

log_schema = StructType([
  StructField("timestamp", TimestampType(), False),
  StructField("version", ByteType(), False),
  StructField("message", StringType(), False),
  StructField("level", StringType(), False),
  StructField("tags", ArrayType(StringType(), False), True),
  StructField("request_id", StringType(), True),
  StructField("session_id", StringType(), True),
  StructField("account_id", StringType(), True),
  StructField("http", StructType([
    StructField("latency", IntegerType(), True),
    StructField("request", StructType([
      StructField("timestamp", TimestampType(), True),
      StructField("title", StringType(), True),
      StructField("address", StringType(), True),
      StructField("method", StringType(), True),
      StructField("ip", StringType(), True),
      StructField("country", StringType(), True),
      StructField("region", StringType(), True),
      StructField("cookies", MapType(StringType(), ArrayType(StringType(), False), False), True),
      StructField("headers", MapType(StringType(), ArrayType(StringType(), False), False), True),
      StructField("parameters", MapType(StringType(), ArrayType(StringType(), False), False), True)
    ]), True),
    StructField("response", StructType([
      StructField("timestamp", TimestampType(), True),
      StructField("title", StringType(), True),
      StructField("status", ShortType(), True),
      StructField("cookies", MapType(StringType(), ArrayType(StringType(), False), False), True),
      StructField("headers", MapType(StringType(), ArrayType(StringType(), False), False), True),
    ]), True)
  ]), True)
])
