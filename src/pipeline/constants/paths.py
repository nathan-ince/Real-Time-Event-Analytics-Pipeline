"""
The primary focus of this module is to define path constants.
"""

from enum import Enum
from pathlib import Path

SAMPLE_DATA_PATH = Path("data/sample.json")

SYSTEMS_CONFIG_PATH = Path("src/pipeline/config/systems.json")

PRODUCTS_DIRECTORY_PATH = Path("src/pipeline/config/products")

class ProductCatalogPath(Enum):
  HATS = PRODUCTS_DIRECTORY_PATH / "hats.yml"
  PANTS = PRODUCTS_DIRECTORY_PATH / "pants.yml"
  SHIRTS = PRODUCTS_DIRECTORY_PATH / "shirts.yml"
  SHOES = PRODUCTS_DIRECTORY_PATH / "shoes.yml"
  SHORTS = PRODUCTS_DIRECTORY_PATH / "shorts.yml"
  SOCKS = PRODUCTS_DIRECTORY_PATH / "socks.yml"
  UNDERWEAR = PRODUCTS_DIRECTORY_PATH / "underwear.yml"
