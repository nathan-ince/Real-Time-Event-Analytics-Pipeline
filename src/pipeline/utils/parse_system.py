# Import Modules

from typing import Literal, TypedDict

from helpers.utils.verify_dict import verify_dict
from helpers.utils.verify_keys import verify_keys

from pipeline.models.system import System

# Parse System

class ParseSystemSuccessResult(TypedDict):
  success: Literal[True]
  system: System

class ParseSystemFailureResultA(TypedDict):
  success: Literal[False]
  reason: Literal["object is not a dictionary"]

class ParseSystemFailureResultB(TypedDict):
  success: Literal[False]
  reason: Literal["object is missing attributes"]
  missing: list[str]

ParseSystemResult = ParseSystemSuccessResult | ParseSystemFailureResultA | ParseSystemFailureResultB

def parse_system(obj) -> ParseSystemResult:
  if not verify_dict(obj): return {
    "success": False,
    "reason": "object is not a dictionary"
  }
  result = verify_keys(obj, "ip", "country", "region", "user_agent")
  if result["success"] is False: return {
    "success": False,
    "reason": "object is missing attributes",
    "missing": result["missing"]
  }
  return {
    "success": True,
    "system": {
      "ip": obj["ip"],
      "country": obj["country"],
      "region": obj["region"],
      "user_agent": obj["user_agent"],
    }
  }
