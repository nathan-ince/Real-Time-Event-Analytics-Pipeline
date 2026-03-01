# Import Modules

from pathlib import Path
from typing import Literal, TypedDict

# Verify File

class VerifyFileSuccessResult(TypedDict):
  success: Literal[True]

class VerifyFileFailureResultA(TypedDict):
  success: Literal[False]
  reason: Literal["file was not found"]

class VerifyFileFailureResultB(TypedDict):
  success: Literal[False]
  reason: Literal["item is not a file"]

VerifyFileResult = VerifyFileSuccessResult | VerifyFileFailureResultA | VerifyFileFailureResultB

def verify_file(path: Path) -> VerifyFileResult:
  if not path.exists():
    return { "success": False, "reason": "file was not found" }
  if not path.is_file():
    return { "success": False, "reason": "item is not a file" }
  return { "success": True }
