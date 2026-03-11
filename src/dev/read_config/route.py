""""""

import traceback, yaml

from typing import Annotated

from pydantic import BaseModel, ValidationError
from pydantic.types import StringConstraints

HTTPMethod = Annotated[str, StringConstraints(pattern="^(GET|POST|PUT|DELETE|PATCH|OPTIONS|HEAD)$")]

class Route(BaseModel):
  class Request(BaseModel):
    title: str
    address: str
    method: HTTPMethod
  request: Request
  class Response(BaseModel):
    title: str
    code: int
  response: list[Response]

ROUTE_CONFIG_PATH = "src/dev/catalog/route.yml"

def read_route_config() -> list[Route] | None:
  try:
    with open(ROUTE_CONFIG_PATH) as file:
      content = yaml.safe_load(file)
    return [Route.model_validate(item) for item in content]
  except ValidationError as e:
    print("Error Reading Route Config -> Validation Error", end="\n\n")
    traceback.print_exception(e)
    print()
  except Exception as e:
    print("Error Reading Route Config -> Unknown Exception", end="\n\n")
    traceback.print_exception(e)
    print()
