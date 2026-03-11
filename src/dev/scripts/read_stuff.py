""""""

import json, sys, random

from faker import Faker

from dev.read_config.route import read_route_config
from dev.read_config.category import read_category_config
from dev.read_config.product import read_product_config, ProductCategoryPath

if __name__ == "__main__":
  fake = Faker()
  print()
  routes = read_route_config()
  if routes is None: sys.exit(1)
  categories = read_category_config()
  if categories is None: sys.exit(1)
  print(json.dumps(categories, indent=2))
  hats = read_product_config(ProductCategoryPath.HATS)
  if hats is None: sys.exit(1)
  print(json.dumps([hat.model_dump() for hat in hats], indent=2))

  hat_id_list = [hat.id for hat in hats]
  r = random.choices()