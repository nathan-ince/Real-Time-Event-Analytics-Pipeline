import traceback

from typing import Literal, TypedDict, Union

from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import TopicAlreadyExistsError

class CreateKafkaTopicResultSuccessA(TypedDict):
  success: Literal[True]
  reason: Literal["created"]

class CreateKafkaTopicResultSuccessB(TypedDict):
  success: Literal[True]
  reason: Literal["already-exists"]

class CreateKafkaTopicResultFailure(TypedDict):
  success: Literal[False]
  reason: Literal["unknown-exception"]

CreateKafkaTopicResult = Union[
  CreateKafkaTopicResultSuccessA,
  CreateKafkaTopicResultSuccessB,
  CreateKafkaTopicResultFailure
]

def create_kafka_topic(kafka_admin_client: KafkaAdminClient, name: str, num_partitions: int, replication_factor: int) -> CreateKafkaTopicResult:
  try:
    print("🚀 Creating Kafka Topic", end="\n\n")
    topic = NewTopic(
      name=name,
      num_partitions=num_partitions,
      replication_factor=replication_factor
    )
    kafka_admin_client.create_topics([topic])
    print("✅ Kafka Topic Created", end="\n\n")
    return { "success": True, "reason": "created" }
  except TopicAlreadyExistsError:
    print("✅ Kafka Topic Already Exists", end="\n\n")
    return { "success": True, "reason": "already-exists" }
  except Exception as exc:
    print("❌ Error Creating Kafka Topic")
    traceback.print_exception(exc)
    print()
    return { "success": False, "reason": "unknown-exception" }
