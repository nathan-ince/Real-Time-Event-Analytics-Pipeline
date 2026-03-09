import json

from helpers.kafka.build_kafka_consumer import build_kafka_consumer

from pipeline.constants.kafka_logs_topic_name import KAFKA_LOGS_TOPIC_NAME

# Deserializer

def deserializer(value: bytes) -> str:
  return json.loads(value.decode("utf-8"))

# Main

if __name__ == "__main__":
  print()
  consumer = build_kafka_consumer(KAFKA_LOGS_TOPIC_NAME, "localhost:29092", deserializer, "earliest")
  for msg in consumer:
    print(msg.value)
