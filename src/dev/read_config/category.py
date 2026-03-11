""""""

import traceback, yaml

from typing import cast

CATEGORY_CONFIG_PATH = "src/dev/catalog/product/category.yml"

def read_category_config() -> list[str] | None:
  try:
    with open(CATEGORY_CONFIG_PATH) as file:
      content = yaml.safe_load(file)
    if not isinstance(content, list):
      print("Error Reading Category Config -> Object Not a List", end="\n\n")
      return None
    for item in content:
      if not isinstance(item, str):
        print("Error Reading Category Config -> Item Not a String", end="\n\n")
        return None
    return cast(list[str], content)
  except Exception as e:
    print("Error Reading Category Config -> Unknown Exception", end="\n\n")
    traceback.print_exception(e)
    print()
    return None
