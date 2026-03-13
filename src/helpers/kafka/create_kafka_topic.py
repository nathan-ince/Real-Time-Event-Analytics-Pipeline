"""
The primary focus of this module is a helper function to create a Kafka topic.
"""

from typing import NamedTuple

from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import TopicAlreadyExistsError

class KafkaTopicConfig(NamedTuple):
  name: str
  num_partitions: int = -1
  replication_factor: int = -1
  replica_assignments: dict[int, int] | None = None
  topic_configs: dict[str, str] | None = None

class CreateKafkaTopicError(Exception):
  title: str = "Create Kafka Topic Error"
  def __init__(self: "CreateKafkaTopicError"): pass
  def get_title(self: "CreateKafkaTopicError"): return CreateKafkaTopicError.title

def create_kafka_topic(kafka_admin_client: KafkaAdminClient, kafka_topic_config: KafkaTopicConfig) -> None:
  try:
    print("🚀 Creating Kafka Topic", end="\n\n")
    topic = NewTopic(
      name=kafka_topic_config.name,
      num_partitions=kafka_topic_config.num_partitions,
      replication_factor=kafka_topic_config.replication_factor,
      replica_assignments=kafka_topic_config.replica_assignments,
      topic_configs=kafka_topic_config.topic_configs
    )
    kafka_admin_client.create_topics([topic])
    print("✅ Kafka Topic Created", end="\n\n")
  except Exception as e:
    if isinstance(e, TopicAlreadyExistsError):
      print("✅ Kafka Topic Already Exists", end="\n\n")
      return None
    print("❌ Error Creating Kafka Topic", end="\n\n")
    raise CreateKafkaTopicError() from e
