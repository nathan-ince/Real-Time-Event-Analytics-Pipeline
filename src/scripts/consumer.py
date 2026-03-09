import json

from kafka import KafkaConsumer

from pipeline.constants.kafka_logs_topic_name import KAFKA_LOGS_TOPIC_NAME

def deserialize(value: bytes) -> str:
  return json.loads(value.decode("utf-8"))

def build_consumer() -> KafkaConsumer:
  return KafkaConsumer(
    KAFKA_LOGS_TOPIC_NAME,
    bootstrap_servers="localhost:29092",
    value_deserializer=deserialize,
    auto_offset_reset="earliest"
  )

if __name__ == "__main__":
  print()
  consumer = build_consumer()
  for msg in consumer:
    print(msg.value)
