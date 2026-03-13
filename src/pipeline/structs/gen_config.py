"""
The primary focus of this module is to define a configuration model for generation.
"""

from typing import NamedTuple

from kafka import KafkaProducer

from pipeline.structs.product import Product
from pipeline.structs.system import System
from pipeline.structs.system_state import SystemState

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
