""""""

import traceback, yaml

from enum import Enum
from pathlib import Path
from pydantic import ValidationError

from dev.v2.models.product import Product

PRODUCT_CATEGORY_BASE_PATH = Path("src/dev/v2/config/products")

class ProductCatalogPath(Enum):
  HATS = PRODUCT_CATEGORY_BASE_PATH / "hats.yml"
  PANTS = PRODUCT_CATEGORY_BASE_PATH / "pants.yml"
  SHIRTS = PRODUCT_CATEGORY_BASE_PATH / "shirts.yml"
  SHOES = PRODUCT_CATEGORY_BASE_PATH / "shoes.yml"
  SHORTS = PRODUCT_CATEGORY_BASE_PATH / "shorts.yml"
  SOCKS = PRODUCT_CATEGORY_BASE_PATH / "socks.yml"
  UNDERWEAR = PRODUCT_CATEGORY_BASE_PATH / "underwear.yml"

class LoadProductsException(Exception): pass

def load_products(path: ProductCatalogPath) -> list[Product]:
  try:
    with open(path.value) as file:
      content = yaml.safe_load(file)
    return [Product.model_validate(item) for item in content]
  except FileNotFoundError as e:
    print("Error Reading Route Config -> File Not Found", end="\n\n")
    traceback.print_exception(e)
    print()
    raise LoadProductsException() from e
  except ValidationError as e:
    print("Error Reading Route Config -> Validation Error", end="\n\n")
    traceback.print_exception(e)
    print()
    raise LoadProductsException() from e
  except Exception as e:
    print("Error Reading Route Config -> Unknown Exception", end="\n\n")
    traceback.print_exception(e)
    print()
    raise LoadProductsException() from e
