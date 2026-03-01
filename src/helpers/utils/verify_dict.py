# Import Modules

from typing import TypeGuard

# Verify Dictionary

def verify_dict(obj) -> TypeGuard[dict]:
  return isinstance(obj, dict)
