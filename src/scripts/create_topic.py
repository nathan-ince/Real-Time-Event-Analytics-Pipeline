import traceback

from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import TopicAlreadyExistsError

from pipeline.constants.kafka_logs_topic_name import KAFKA_LOGS_TOPIC_NAME

if __name__ == "__main__":

  admin = KafkaAdminClient(
    bootstrap_servers=["localhost:29092"],
    client_id="kafka-admin-client"
  )
  
  topic = NewTopic(
    name=KAFKA_LOGS_TOPIC_NAME,
    num_partitions=1,
    replication_factor=1
  )

  try:
    admin.create_topics([topic])
    print("✅ Kafka Topic Created Successfully")
  except TopicAlreadyExistsError:
    print("✅ Kafka Topic Already Exists")
  except Exception as exc:
    print("❌ Error Creating Kafka Topic")
    traceback.print_exception(exc)
