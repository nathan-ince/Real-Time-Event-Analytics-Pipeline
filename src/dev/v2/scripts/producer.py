""""""

import json, random, sys, time

from kafka import KafkaProducer
from pathlib import Path
from threading import Thread
from typing import NamedTuple, TypedDict

from helpers.utils.generate_current_timestamp import generate_current_timestamp
from helpers.utils.generate_random_uuid import generate_random_uuid

from pipeline.enums.log_level import LogLevel
from pipeline.models.system import System
from pipeline.utils.get_systems import get_systems

from pipeline.constants.kafka_logs_topic_name import KAFKA_LOGS_TOPIC_NAME

from dev.v2.models.product import Product
from dev.v2.utils.load_products import load_products, ProductCatalogPath
from dev.v2.large import RequestVariant, ResponseVariant, choose_request, choose_response

# Verify Systems File Path

def verify_systems_file_path():
  key = input(f"Is this the correct path for the systems configuration file? → '{SYSTEMS_JSON_FILE_PATH}' → (y/n) → ")
  if key != "y":
    print(f"You did not enter 'y' → You entered '{key}' → Please try again when you are ready.", end="\n\n")
    sys.exit(0)
  if key == "y":
    print(f"You entered '{key}' → Next", end="\n\n")

# Load Systems from File

SYSTEMS_JSON_FILE_PATH = Path("src/pipeline/config/systems.json")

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

# Simulate Startup & Shutdown

STARTUP_FAILURE_RATE = 1/20

def simulate_startup() -> list:
  logs = [
    { "timestamp": generate_current_timestamp(), "version": 1, "message": "Starting Application on Port 8080", "level": LogLevel.INFO.value }
  ]
  if random.random() < STARTUP_FAILURE_RATE:
    logs.append({ "timestamp": generate_current_timestamp(), "version": 1, "message": "Error Starting Application on Port 8080", "level": LogLevel.ERROR.value })
    logs.append({ "timestamp": generate_current_timestamp(), "version": 1, "message": "Restarting Application on Port 8080", "level": LogLevel.INFO.value })
  logs.append({ "timestamp": generate_current_timestamp(), "version": 1, "message": "Application Started on Port 8080", "level": LogLevel.INFO.value })
  return logs

def simulate_shutdown() -> list:
  return [
    { "timestamp": generate_current_timestamp(), "version": 1, "message": "Stopping Application on Port 8080", "level": LogLevel.INFO.value },
    { "timestamp": generate_current_timestamp(), "version": 1, "message": "Application Stopped on Port 8080", "level": LogLevel.INFO.value }
  ]

# Select Average Request Per Minute

MINIMUM_AVERAGE_REQUESTS_PER_MINUTE = 10
MAXIMUM_AVERAGE_REQUESTS_PER_MINUTE = 40

def select_average_requets_per_minute() -> int:
  """
  This function will generate a random integer to determine the approximate number requests per second for a system.

  The returned integer will be in the provided range (inclusive on both ends)
  """
  return random.randint(MINIMUM_AVERAGE_REQUESTS_PER_MINUTE, MAXIMUM_AVERAGE_REQUESTS_PER_MINUTE)

# System State

class SystemState:
  def __init__(self: "SystemState", is_active: bool = False):
    self.is_active = is_active

# Select Event Delay Range (time between requests)

VARIANCE_FACTOR = 0.8

def select_event_delay_range(avg_rpm: int) -> tuple[float, float]:
  min_delay = (avg := (60 / avg_rpm)) - (VARIANCE_FACTOR * avg)
  max_delay = (avg := (60 / avg_rpm)) + (VARIANCE_FACTOR * avg)
  return min_delay, max_delay

# Log Generation Stuff

def build_request_section(system: System, request: RequestVariant, address: str | None = None):
  return {
    "timestamp": generate_current_timestamp(),
    "title": request.title,
    "address": address if address is not None else request.address,
    "method": request.method.value,
    "ip": system["ip"],
    "country": system["country"],
    "region": system["region"],
    "cookies": None,
    "headers": {
      "user-agent": [system["user_agent"]]
    },
    "parameters": None,
  }



def build_response_section(response: ResponseVariant):
  return {
    "timestamp": generate_current_timestamp(),
    "title": response.title,
    "status": response.status,
    "cookies": None,
    "headers": None
  }

def get_log_level_from_status(status: int):
  f = (status // 100)
  if f == 1: return LogLevel.INFO
  elif f == 2: return LogLevel.INFO
  elif f == 3: return LogLevel.INFO
  elif f == 4: return LogLevel.WARNING
  elif f == 5: return LogLevel.ERROR
  else: return None

def build_http_event(
  system: System,
  request: RequestVariant,
  response: ResponseVariant,
  address: str | None = None
):
  request_section = build_request_section(system, request, address)
  response_section = build_response_section(response)

  http = {
    "latency": random.randint(20, 500),
    "request": request_section,
    "response": response_section
  }

  level = get_log_level_from_status(response.status)
  message = "This is a sentence that we can generate for the logs."
  if level == None:
    level = LogLevel.DEBUG
    message = "We received an unexpected status code."

  return {
    "timestamp": generate_current_timestamp(),
    "version": 1,
    "message": message,
    "level": level.value,
    "tags": ["http"],
    "request_id": str(generate_random_uuid()),
    "session_id": None,
    "account_id": None,
    "http": http
  }

# Gen Config

class Inventory(NamedTuple):
  hats: list[Product]
  pants: list[Product]
  shirts: list[Product]
  shoes: list[Product]
  shorts: list[Product]
  socks: list[Product]
  underwear: list[Product]

class Popularity(NamedTuple):
  hats: list[float]
  pants: list[float]
  shirts: list[float]
  shoes: list[float]
  shorts: list[float]
  socks: list[float]
  underwear: list[float]

class GenConfig(NamedTuple):
  systems: list[System]
  dynamics: dict[str, SystemState]
  inventory: Inventory
  popularity: Popularity
  producer: KafkaProducer
  logs: list[str]

# Start Async Generation Loop (per system)

def start_async_generation_loop(config: GenConfig, system: System):
  avg_rpm = select_average_requets_per_minute()
  min_delay, max_delay = select_event_delay_range(avg_rpm)
  request = RequestVariant.ViewHomePage
  response = None

  while config.dynamics[system["ip"]].is_active:
    response = choose_response(request)

    address = request.address

    match request:
      case RequestVariant.ViewSpecificHat:
        address = request.address.format(
          id=random.choices(config.inventory.hats, config.popularity.hats)[0].id
        )
      case RequestVariant.ViewSpecificPants:
        address = request.address.format(
          id=random.choices(config.inventory.pants, config.popularity.pants)[0].id
        )
      case RequestVariant.ViewSpecificShirt:
        address = request.address.format(
          id=random.choices(config.inventory.shirts, config.popularity.shirts)[0].id
        )
      case RequestVariant.ViewSpecificShoes:
        address = request.address.format(
          id=random.choices(config.inventory.shoes, config.popularity.shoes)[0].id
        )
      case RequestVariant.ViewSpecificShorts:
        address = request.address.format(
          id=random.choices(config.inventory.shorts, config.popularity.shorts)[0].id
        )
      case RequestVariant.ViewSpecificSocks:
        address = request.address.format(
          id=random.choices(config.inventory.socks, config.popularity.socks)[0].id
        )
      case RequestVariant.ViewSpecificUnderwear:
        address = request.address.format(
          id=random.choices(config.inventory.underwear, config.popularity.underwear)[0].id
        )
    log = build_http_event(system, request, response, address)
    # config.producer.send(KAFKA_LOGS_TOPIC_NAME, log)
    print(log)
    time.sleep(random.uniform(min_delay, max_delay))
    if config.dynamics[system["ip"]].is_active:
      # config.producer.send(KAFKA_LOGS_TOPIC_NAME, log)
      config.logs.append(json.dumps(log) + "\n")
      request = choose_request(response)

# More Async Stuff (per system)

def enable_system(config: GenConfig, system: System):
  config.dynamics[system["ip"]].is_active = True
  Thread(target=start_async_generation_loop, args=(config, system), daemon=True).start()

def disable_system(system: System, dynamics: dict[str, SystemState]):
  dynamics[system["ip"]].is_active = False

def toggle_systems(config: GenConfig):
  for system in config.systems:
    toggle = random.choices([True, False], [0.5, 0.5])[0]
    if toggle:
      if config.dynamics[system["ip"]].is_active: disable_system(system, config.dynamics)
      else: enable_system(config, system)

def start_async_toggle_systems_loop(config: GenConfig):
  while True:
    toggle_systems(config)
    time.sleep(30)

# Kafka Value Serializer

def kafka_value_serializer(value: str) -> bytes:
  return json.dumps(value).encode("utf-8")

# Get Normalized Weights

def get_normalized_weights(n: int) -> list[float]:
  raw = [random.randint(1, 5) for _ in range(n)]
  total = sum(raw)
  normalized = list(map(lambda x: x / total, raw))
  return normalized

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
    hats = get_normalized_weights(len(inventory.hats)),
    pants = get_normalized_weights(len(inventory.pants)),
    shirts = get_normalized_weights(len(inventory.shirts)),
    shoes = get_normalized_weights(len(inventory.shoes)),
    shorts = get_normalized_weights(len(inventory.shorts)),
    socks = get_normalized_weights(len(inventory.socks)),
    underwear = get_normalized_weights(len(inventory.underwear)),
  )
  producer = KafkaProducer(
    bootstrap_servers = "localhost:29092",
    value_serializer = kafka_value_serializer
  )
  logs: list[str] = []
  config = GenConfig(
    systems = systems,
    dynamics = {system["ip"]: SystemState() for system in systems},
    inventory = inventory,
    popularity = popularity,
    producer = producer,
    logs = logs
  )
  Thread(target=start_async_toggle_systems_loop, args=(config,), daemon=True).start()
  input("stop generation press enter")
  with open("data/v2.json", mode = "a") as file:
    file.writelines(json.dumps(log) + "\n" for log in simulate_startup())
    file.writelines(config.logs)
    file.writelines(json.dumps(log) + "\n" for log in simulate_shutdown())
  for state in config.dynamics.values():
    state.is_active = False

# Run Script

if __name__ == "__main__":
  print()
  main()
