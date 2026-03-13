"""
The primary focus of this module is a helper function that builds an instance of `KafkaAdminClient`.
"""

from typing import NamedTuple

from kafka.admin import KafkaAdminClient
from kafka.errors import NoBrokersAvailable, UnrecognizedBrokerVersion, KafkaError

class CreateKafkaAdminClientConfig(NamedTuple):
  bootstrap_servers: str
  client_id: str = "my_kafka_admin_client"

class CreateKafkaAdminClientError(Exception):
  title: str = "Create Kafka Admin Client Error"
  def __init__(self: "CreateKafkaAdminClientError"): pass
  def get_title(self: "CreateKafkaAdminClientError"): return CreateKafkaAdminClientError.title

def create_kafka_admin_client(config: CreateKafkaAdminClientConfig) -> KafkaAdminClient:
  try:
    print("🚀 Creating Kafka Admin Client", end="\n\n")
    kafka_admin_client = KafkaAdminClient(
      bootstrap_servers = config.bootstrap_servers,
      client_id = config.client_id
    )
    print("✅ Created Kafka Admin Client", end="\n\n")
    return kafka_admin_client
  except Exception as e:
    print("❌ Error Creating Kafka Admin Client", end="\n\n")
    if isinstance(e, NoBrokersAvailable):
      print("📙 No Brokers Available", end="\n\n")
      print("❓ Did you run the docker compose file? If not, do that.")
      print("❓ Did you just run the docker compose file? If so, try again.", end="\n\n")
    elif isinstance(e, UnrecognizedBrokerVersion):
      print("📙 Unrecognized Broker Version", end="\n\n")
      print("❓ Did you just run the docker compose file? If so, try again.", end="\n\n")
    elif isinstance(e, KafkaError):
      print("📙 Kafka Error", end="\n\n")
    else:
      print("📙 Exception", end="\n\n")
    raise CreateKafkaAdminClientError() from e
