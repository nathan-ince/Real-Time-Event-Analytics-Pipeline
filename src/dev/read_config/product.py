""""""

import traceback, yaml

from pathlib import Path

from pydantic import BaseModel, ValidationError

from helpers.enums.flex_enum import FlexStringEnum

PRODUCT_CATEGORY_BASE_PATH = Path("src/dev/catalog/product/category")

class ProductCategoryPath(FlexStringEnum):
  HATS = str(PRODUCT_CATEGORY_BASE_PATH / "hats.yml")
  PANTS = str(PRODUCT_CATEGORY_BASE_PATH / "pants.yml")
  SHIRTS = str(PRODUCT_CATEGORY_BASE_PATH / "shirts.yml")
  SHOES = str(PRODUCT_CATEGORY_BASE_PATH / "shoes.yml")
  SHORTS = str(PRODUCT_CATEGORY_BASE_PATH / "shorts.yml")
  SOCKS = str(PRODUCT_CATEGORY_BASE_PATH / "socks.yml")
  UNDERWEAR = str(PRODUCT_CATEGORY_BASE_PATH / "underwear.yml")

class Product(BaseModel):
  id: str
  name: str

def read_product_config(path: str) -> list[Product] | None:
  try:
    with open(path) as file:
      content = yaml.safe_load(file)
    return [Product.model_validate(item) for item in content]
  except ValidationError as e:
    print("Error Reading Route Config -> Validation Error", end="\n\n")
    traceback.print_exception(e)
    print()
  except Exception as e:
    print("Error Reading Route Config -> Unknown Exception", end="\n\n")
    traceback.print_exception(e)
    print()
