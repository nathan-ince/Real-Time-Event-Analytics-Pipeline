from typing import Callable, Concatenate, TypeVar, ParamSpec

from kafka import KafkaProducer

P = ParamSpec("P")
T = TypeVar("T")

def with_kafka_producer(kafka_producer: KafkaProducer, function: Callable[Concatenate[KafkaProducer, P], T], *args: P.args, **kwargs: P.kwargs):
  try: return function(kafka_producer, *args, **kwargs)
  finally:
    print("🚀 Closing Kafka Producer", end="\n\n")
    kafka_producer.close()
    print("✅ Kafka Producer Closed", end="\n\n")
