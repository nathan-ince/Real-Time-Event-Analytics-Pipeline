# Import Modules

from typing import TypeGuard

# Verify List

def verify_list(obj) -> TypeGuard[list]:
  return isinstance(obj, list)
