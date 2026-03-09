# Import Modules

import json
import sys
import time

from kafka import KafkaProducer
from threading import Thread
from typing import Literal, TypedDict, Union

from helpers.kafka.build_kafka_producer import build_kafka_producer
from helpers.kafka.with_kafka_producer import with_kafka_producer

from pipeline.constants.systems_json_file_path import SYSTEMS_JSON_FILE_PATH
from pipeline.models.system import System
from pipeline.utils.get_systems import get_systems
from pipeline.utils.print_systems import print_systems

from pipeline.constants.kafka_logs_topic_name import KAFKA_LOGS_TOPIC_NAME
from pipeline.models.signal import Signal
from pipeline.generation.simulate_server import simulate_shutdown, simulate_startup
from pipeline.generation.temporary import activate_system, select_average_requets_per_minute, select_active_system

# Verify Systems File Path

def verify_systems_file_path():
  key = input(f"Is this the correct path for the systems configuration file? → '{SYSTEMS_JSON_FILE_PATH}' → (y/n) → ")
  if key != "y":
    print(f"You did not enter 'y' → You entered '{key}' → Please try again when you are ready.", end="\n\n")
    sys.exit(0)
  if key == "y":
    print(f"You entered '{key}' → Next", end="\n\n")

# Load Systems

def load_systems() -> list[System]:
  print("Loading Systems → ", end="")
  result = get_systems(path := SYSTEMS_JSON_FILE_PATH)
  if result["success"] is False:
    print("Failure")
    match result["reason"]:
      case "file was not found": print(f"reason = {result['reason']} :: path = {str(path)}", end="\n\n")
      case "item is not a file": print(f"reason = {result['reason']} :: path = {str(path)}", end="\n\n")
      case "object is not a list": print(f"reason = {result['reason']} :: actual = {str(result['actual'])} :: path = {str(path)}", end="\n\n")
      case "object is not a dictionary": print(f"reason = {result['reason']} :: actual = {str(result['actual'])} :: index = {str(result['index'])} :: path = {str(path)}", end="\n\n")
      case "object is missing attributes": print(f"reason = {result['reason']} :: missing = {str(result['missing'])} :: index = {str(result['index'])} :: path = {str(path)}", end="\n\n")
      case "unknown exception":
        print(f"reason = {result['reason']} :: exception = {str(result['exception'].__class__.__name__)} :: path = {str(path)}")
        print(result["exception"], end="\n\n")
    sys.exit(1)
  print("Success", end="\n\n")
  return result["systems"]

# Wtih Kafka Producer Helper

class WithKafkaAdminProducerResultSuccess(TypedDict):
  success: Literal[True]

class WithKafkaAdminProducerResultFailure(TypedDict):
  success: Literal[False]
  reason: Literal["create-kafka-topic-failure → unknown-exception"]

WithKafkaAdminProducerResult = Union[
  WithKafkaAdminProducerResultSuccess,
  WithKafkaAdminProducerResultFailure
]

def with_kafka_producer_helper(producer: KafkaProducer):
  # Simulate Startup
  print("🚀 Generator Started", end="\n\n") # if nothing happens at this point, ensure the docker container is running
  for log in simulate_startup():
    producer.send(KAFKA_LOGS_TOPIC_NAME, log)
  # Simulate Systems
  signal: Signal = { "active": True }
  threads: list[Thread] = []
  for system in systems:
    if select_active_system():
      avg_rpm = select_average_requets_per_minute()
      thread = Thread(target=activate_system, args=(system, signal, producer, avg_rpm), daemon=True)
      thread.start()
      threads.append(thread)
  # Stop Generation
  input("Enter Anything to Stop Generation → ")
  print("\n✅ Generation Complete", end="\n\n")
  # Simulate Shutdown
  signal["active"] = False
  for log in simulate_shutdown():
    producer.send(KAFKA_LOGS_TOPIC_NAME, log)

# Serializer

def serializer(value: str) -> bytes:
  return json.dumps(value).encode("utf-8")

# Main

if __name__ == "__main__":
  print()
  # verify_systems_file_path() # 1a → not necessary → can be commented out
  systems = load_systems() # 1b → necessary
  # print_systems(systems) # 1c → not necessary → can be commented out
  producer = build_kafka_producer((4, 2, 0), "localhost:29092", serializer)    
  with_kafka_producer(producer, with_kafka_producer_helper)
