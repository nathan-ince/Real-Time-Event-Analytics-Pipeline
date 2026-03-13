"""
The primary focus of this module is a script to create a specific Kafka topic.
"""

from kafka.admin import KafkaAdminClient

from helpers.kafka.create_kafka_admin_client import create_kafka_admin_client, CreateKafkaAdminClientConfig
from helpers.kafka.create_kafka_topic import create_kafka_topic, KafkaTopicConfig
from helpers.kafka.with_kafka_admin_client import with_kafka_admin_client

from pipeline.constants.values import KAFKA_LOGS_TOPIC_NAME, KAFKA_BOOTSTRAP_SERVERS

def with_kafka_admin_client_helper(kafka_admin_client: KafkaAdminClient) -> None:
  create_kafka_topic(kafka_admin_client, KafkaTopicConfig(KAFKA_LOGS_TOPIC_NAME, 3, 1))

if __name__ == "__main__":
  kafka_admin_client = create_kafka_admin_client(CreateKafkaAdminClientConfig(KAFKA_BOOTSTRAP_SERVERS))
  with_kafka_admin_client(kafka_admin_client, with_kafka_admin_client_helper)
