# Import Modules

import random
import time

from kafka import KafkaProducer

from pipeline.constants.kafka_logs_topic_name import KAFKA_LOGS_TOPIC_NAME
from pipeline.models.signal import Signal
from pipeline.models.system import System
from pipeline.generation.workspace import generate_log

# Configuration

ACTIVE_SYSTEM_RATIO = 0.7 # 70%
MINIMUM_AVERAGE_REQUESTS_PER_MINUTE = 1
MAXIMUM_AVERAGE_REQUESTS_PER_MINUTE = 20
VARIANCE_FACTOR = 0.8 # 80% - how far can the delay between requests skew from the average, in either direction

# Module Code

def select_active_system() -> bool:
  return random.random() < ACTIVE_SYSTEM_RATIO

def select_average_requets_per_minute() -> int:
  """
  This function will generate a random integer to determine the approximate number requests per second for a system.

  The returned integer will be in the provided range (inclusive on both ends)
  """
  return random.randint(MINIMUM_AVERAGE_REQUESTS_PER_MINUTE, MAXIMUM_AVERAGE_REQUESTS_PER_MINUTE)

def activate_system(system: System, signal: Signal, producer: KafkaProducer, avg_rpm: int): # avg_rpm = average requests per minute - vf = variance factor
  min_delay = (avg := (60 / avg_rpm)) - (VARIANCE_FACTOR * avg)
  max_delay = (avg := (60 / avg_rpm)) + (VARIANCE_FACTOR * avg)
  while signal["active"]:
    log = generate_log(system)
    time.sleep(random.uniform(min_delay, max_delay))
    if signal["active"]: producer.send(KAFKA_LOGS_TOPIC_NAME, log)
