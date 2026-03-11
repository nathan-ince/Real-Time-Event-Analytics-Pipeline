import sys

from typing import Literal, TypedDict, Union

from kafka.admin import KafkaAdminClient

from helpers.kafka.create_kafka_topic import create_kafka_topic
from helpers.kafka.get_kafka_admin_client import get_kafka_admin_client
from helpers.kafka.with_kafka_admin_client import with_kafka_admin_client

from pipeline.constants.kafka_logs_topic_name import KAFKA_LOGS_TOPIC_NAME

class WithKafkaAdminClientHelperResultSuccess(TypedDict):
  success: Literal[True]

class WithKafkaAdminClientHelperResultFailure(TypedDict):
  success: Literal[False]
  reason: Literal["create-kafka-topic-failure → unknown-exception"]

WithKafkaAdminClientHelperResult = Union[
  WithKafkaAdminClientHelperResultSuccess,
  WithKafkaAdminClientHelperResultFailure
]

def with_kafka_admin_client_helper(kafka_admin_client: KafkaAdminClient) -> WithKafkaAdminClientHelperResult:
  create_kafka_topic_result = create_kafka_topic(kafka_admin_client, KAFKA_LOGS_TOPIC_NAME, 3, 1)
  if create_kafka_topic_result["success"] is False:
    return { "success": False, "reason": "create-kafka-topic-failure → " + create_kafka_topic_result["reason"] }
  return { "success": True }

if __name__ == "__main__":
  print()
  result = get_kafka_admin_client(["localhost:29092"], "kafka-admin-client")
  if result["success"] is False: sys.exit(1)
  kafka_admin_client = result["kafka_admin_client"]
  result = with_kafka_admin_client(kafka_admin_client, with_kafka_admin_client_helper)
  if result["success"] is False: sys.exit(1)
