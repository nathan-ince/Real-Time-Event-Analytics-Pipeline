"""
The primary focus of this module is a helper function that automatically closes the provided `KafkaAdminClient` when finished.
"""

from typing import Callable, Concatenate, TypeVar, ParamSpec

from kafka import KafkaAdminClient

P = ParamSpec("P")
T = TypeVar("T")

def with_kafka_admin_client(kafka_admin_client: KafkaAdminClient, function: Callable[Concatenate[KafkaAdminClient, P], T], *args: P.args, **kwargs: P.kwargs):
  try: return function(kafka_admin_client, *args, **kwargs)
  finally:
    print("🚀 Closing Kafka Admin Client", end="\n\n")
    kafka_admin_client.close()
    print("✅ Kafka Admin Client Closed", end="\n\n")
