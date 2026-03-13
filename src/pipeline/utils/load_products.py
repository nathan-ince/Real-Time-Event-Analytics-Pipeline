"""
The primary focus of this module is a function to load product models from a config file.
"""

import yaml

from enum import Enum
from pathlib import Path
from pydantic import ValidationError

from pipeline.structs.product import Product

PRODUCT_CATEGORY_BASE_PATH = Path("src/pipeline/config/products")

class ProductCatalogPath(Enum):
  HATS = PRODUCT_CATEGORY_BASE_PATH / "hats.yml"
  PANTS = PRODUCT_CATEGORY_BASE_PATH / "pants.yml"
  SHIRTS = PRODUCT_CATEGORY_BASE_PATH / "shirts.yml"
  SHOES = PRODUCT_CATEGORY_BASE_PATH / "shoes.yml"
  SHORTS = PRODUCT_CATEGORY_BASE_PATH / "shorts.yml"
  SOCKS = PRODUCT_CATEGORY_BASE_PATH / "socks.yml"
  UNDERWEAR = PRODUCT_CATEGORY_BASE_PATH / "underwear.yml"

class LoadProductsError(Exception):
  title: str = "Load Systems Error"
  def __init__(self: "LoadProductsError"): pass
  def get_title(self: "LoadProductsError"): return LoadProductsError.title

def load_products(path: ProductCatalogPath) -> list[Product]:
  try:
    with open(path.value) as file:
      content = yaml.safe_load(file)
    return [Product.model_validate(item) for item in content]
  except Exception as e:
    print("❌ Error Loading Systems", end="\n\n")
    if isinstance(e, FileNotFoundError):
      print("📙 File Not Found", end="\n\n")
      print(f"❓ Is this path correct? {str(path.value)}", end="\n\n")
    elif isinstance(e, ValidationError):
      print("📙 Validation Error", end="\n\n")
    else:
      print("📙 Exception", end="\n\n")
    raise LoadProductsError() from e
