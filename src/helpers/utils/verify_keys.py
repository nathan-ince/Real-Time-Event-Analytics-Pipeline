# Import Modules

from typing import Literal, TypedDict

# Verify Has Attributes

class VerifyKeysSuccessResult(TypedDict):
  success: Literal[True]

class VerifyKeysFailureResult(TypedDict):
  success: Literal[False]
  missing: list[str]

VerifyKeysResult = VerifyKeysSuccessResult | VerifyKeysFailureResult

def verify_keys(dictionary: dict, *attributes: str) -> VerifyKeysResult:
  missing: list[str] = []
  for attribute in attributes:
    if attribute not in dictionary:
      missing.append(attribute)
  if len(missing) == 0:
    return { "success": True }
  else:
    return { "success": False, "missing": missing }
