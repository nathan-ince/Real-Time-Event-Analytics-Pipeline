from kafka import KafkaProducer

from typing import Callable

def build_kafka_producer(api_version: tuple[int, ...], bootstrap_servers: str, value_serializer: Callable[[str], bytes]) -> KafkaProducer:
  return KafkaProducer(
    api_version=api_version,
    bootstrap_servers=bootstrap_servers,
    value_serializer=value_serializer
  )
