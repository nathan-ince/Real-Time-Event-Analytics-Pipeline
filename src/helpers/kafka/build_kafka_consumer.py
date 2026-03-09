from kafka import KafkaConsumer

from typing import Callable

def build_kafka_consumer(topic: str, bootstrap_servers: str, value_deserializer: Callable[[bytes], str], auto_offset_reset: str) -> KafkaConsumer:
  return KafkaConsumer(
    topic,
    bootstrap_servers=bootstrap_servers,
    value_deserializer=value_deserializer,
    auto_offset_reset=auto_offset_reset
  )
