import traceback

from typing import Literal, TypedDict, Union

from kafka.admin import KafkaAdminClient
from kafka.errors import NoBrokersAvailable, UnrecognizedBrokerVersion

class GetKafkaAdminClientResultSuccess(TypedDict):
  success: Literal[True]
  kafka_admin_client: KafkaAdminClient

class GetKafkaAdminClientResultFailureA(TypedDict):
  success: Literal[False]
  reason: Literal["no-brokers-available"]

class GetKafkaAdminClientResultFailureB(TypedDict):
  success: Literal[False]
  reason: Literal["unrecognized-broker-version"]

class GetKafkaAdminClientResultFailureC(TypedDict):
  success: Literal[False]
  reason: Literal["unknown-exception"]

GetKafkaAdminClientResult = Union[
  GetKafkaAdminClientResultSuccess,
  GetKafkaAdminClientResultFailureA,
  GetKafkaAdminClientResultFailureB,
  GetKafkaAdminClientResultFailureC,
]

def get_kafka_admin_client(bootstrap_servers: list[str], client_id: str) -> GetKafkaAdminClientResult:
  try:
    print("🚀 Getting Kafka Admin Client", end="\n\n")
    kafka_admin_client = KafkaAdminClient(
      bootstrap_servers=bootstrap_servers,
      client_id=client_id
    )
    print("✅ Kafka Admin Client Created", end="\n\n")
    return { "success": True, "kafka_admin_client": kafka_admin_client }
  except NoBrokersAvailable as exc:
    print("❌ Error Getting Kafka Admin Client :: No Brokers Available", end="\n\n")
    print("❓ Did you run the docker compose file? If not, do that.", end="\n\n")
    print("❓ Did you just run the docker compose file? If so, try again.", end="\n\n")
    traceback.print_exception(exc)
    print()
    return { "success": False, "reason": "no-brokers-available" }
  except UnrecognizedBrokerVersion as exc:
    print("❌ Error Getting Kafka Admin Client :: Unrecognized Broker Version", end="\n\n")
    print("❓ Did you just run the docker compose file? If so, try again.", end="\n\n")
    traceback.print_exception(exc)
    print()
    return { "success": False, "reason": "unrecognized-broker-version" }
  except Exception as exc:
    print("❌ Error Getting Kafka Admin Client :: Unknown Exception", end="\n\n")
    traceback.print_exception(exc)
    print()
    return { "success": False, "reason": "unknown-exception" }
