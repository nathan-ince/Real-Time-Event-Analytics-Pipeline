"""
The primary focus of this module is a script that produces events for Kafka.
"""

import json, random, time

from kafka import KafkaProducer
from threading import Thread
from uuid import uuid4

from helpers.utils.generate_current_timestamp import generate_current_timestamp
from pipeline.constants.kafka import KAFKA_LOGS_TOPIC_NAME
from pipeline.constants.paths import SAMPLE_DATA_PATH
from pipeline.structs.gen_config import GenConfig, Inventory, Popularity
from pipeline.structs.product import Product
from pipeline.structs.system_state import SystemState
from pipeline.structs.system import System
from pipeline.utils.build_http_event import build_http_event
from pipeline.utils.format_address import format_address
from pipeline.utils.get_avg_rpm import get_avg_rpm
from pipeline.utils.get_event_delay import get_event_delay
from pipeline.utils.load_products import load_products, ProductCatalogPath
from pipeline.utils.load_systems import load_systems
from pipeline.markov_chain import RequestVariant, choose_request, choose_response

# Start Async Generation Loop (per system)

def start_async_generation_loop(config: GenConfig, system: System):
  avg_rpm = get_avg_rpm()
  min_delay, max_delay = get_event_delay(avg_rpm)
  request = RequestVariant.ViewHomePage
  response = None

  while config.dynamics[system.ip].is_active:
    response = choose_response(request)
    address = format_address(config, request)
    log = build_http_event(system, request, response, address)
    print(log)
    time.sleep(random.uniform(min_delay, max_delay))
    if config.dynamics[system.ip].is_active:
      config.producer.send(KAFKA_LOGS_TOPIC_NAME, log)
      # config.logs.append(json.dumps(log) + "\n")
      request = choose_request(response)

# More Async Stuff (per system)

def enable_system(config: GenConfig, system: System):
  config.dynamics[system.ip].is_active = True
  Thread(target=start_async_generation_loop, args=(config, system), daemon=True).start()

def disable_system(system: System, dynamics: dict[str, SystemState]):
  dynamics[system.ip].is_active = False

def toggle_systems(config: GenConfig):
  for system in config.systems:
    toggle = random.choices([True, False], [0.5, 0.5])[0]
    if toggle:
      if config.dynamics[system.ip].is_active: disable_system(system, config.dynamics)
      else: enable_system(config, system)

def start_async_toggle_systems_loop(config: GenConfig):
  while True:
    toggle_systems(config)
    time.sleep(30)

# Kafka Value Serializer

def kafka_value_serializer(value: str) -> bytes:
  return json.dumps(value).encode("utf-8")

# Main Function

def main():
  systems = load_systems()
  inventory = Inventory(
    hats = load_products(ProductCatalogPath.HATS),
    pants = load_products(ProductCatalogPath.PANTS),
    shirts = load_products(ProductCatalogPath.SHIRTS),
    shoes = load_products(ProductCatalogPath.SHOES),
    shorts = load_products(ProductCatalogPath.SHORTS),
    socks = load_products(ProductCatalogPath.SOCKS),
    underwear = load_products(ProductCatalogPath.UNDERWEAR)
  )
  popularity = Popularity(
    hats = [random.randint(1, 5) for _ in range(len(inventory.hats))],
    pants = [random.randint(1, 5) for _ in range(len(inventory.pants))],
    shirts = [random.randint(1, 5) for _ in range(len(inventory.shirts))],
    shoes = [random.randint(1, 5) for _ in range(len(inventory.shoes))],
    shorts = [random.randint(1, 5) for _ in range(len(inventory.shorts))],
    socks = [random.randint(1, 5) for _ in range(len(inventory.socks))],
    underwear = [random.randint(1, 5) for _ in range(len(inventory.underwear))],
  )
  producer = KafkaProducer(
    bootstrap_servers = "localhost:29092",
    value_serializer = kafka_value_serializer
  )
  logs: list[str] = []
  config = GenConfig(
    systems = systems,
    dynamics = {system.ip: SystemState() for system in systems},
    inventory = inventory,
    popularity = popularity,
    producer = producer,
    logs = logs
  )
  Thread(target=start_async_toggle_systems_loop, args=(config,), daemon=True).start()
  input("stop generation press enter")
  # with open(SAMPLE_DATA_PATH, mode = "a") as file:
  #   file.writelines(json.dumps(log) + "\n" for log in simulate_startup())
  #   file.writelines(config.logs)
  #   file.writelines(json.dumps(log) + "\n" for log in simulate_shutdown())
  for state in config.dynamics.values():
    state.is_active = False

# Run Script

if __name__ == "__main__":
  main()
