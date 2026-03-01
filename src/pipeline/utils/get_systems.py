# Import Modules

import json

from pathlib import Path
from typing import Literal, TypedDict

from helpers.utils.verify_file import verify_file
from helpers.utils.verify_list import verify_list

from pipeline.models.system import System
from pipeline.utils.parse_system import parse_system

# Get Systems

class GetSystemsSuccessResult(TypedDict):
  success: Literal[True]
  systems: list[System]

class GetSystemsFailureResultA(TypedDict):
  success: Literal[False]
  reason: Literal["file was not found"]

class GetSystemsFailureResultB(TypedDict):
  success: Literal[False]
  reason: Literal["item is not a file"]

class GetSystemsFailureResultC(TypedDict):
  success: Literal[False]
  reason: Literal["object is not a list"]
  actual: type

class GetSystemsFailureResultD(TypedDict):
  success: Literal[False]
  reason: Literal["object is not a dictionary"]
  actual: type
  index: int

class GetSystemsFailureResultE(TypedDict):
  success: Literal[False]
  reason: Literal["object is missing attributes"]
  missing: list[str]
  index: int

class GetSystemsFailureResultF(TypedDict):
  success: Literal[False]
  reason: Literal["unknown exception"]
  exception: Exception

GetSystemsResult = GetSystemsSuccessResult \
| GetSystemsFailureResultA \
| GetSystemsFailureResultB \
| GetSystemsFailureResultC \
| GetSystemsFailureResultD \
| GetSystemsFailureResultE \
| GetSystemsFailureResultF \

def get_systems(path: Path) -> GetSystemsResult:
  try:
    result = verify_file(path)
    if result["success"] is False:
      match result["reason"]:
        case "file was not found": return { "success": False, "reason": result["reason"] }
        case "item is not a file": return { "success": False, "reason": result["reason"] }
    with path.open("r", encoding="utf-8") as file: data = json.load(file)
    if not verify_list(data): return { "success": False, "reason": "object is not a list", "actual": type(data)}
    systems: list[System] = []
    for index in range(len(data)):
      result = parse_system(item := data[index])
      if result["success"] is False:
        match result["reason"]:
          case "object is not a dictionary": return { "success": False, "reason": result["reason"], "actual": type(item), "index": index }
          case "object is missing attributes": return { "success": False, "reason": result["reason"], "missing": result["missing"], "index": index }
      systems.append(result["system"])
    return { "success": True, "systems": systems }
  except Exception as exc:
    return { "success": False, "reason": "unknown exception", "exception": exc }
