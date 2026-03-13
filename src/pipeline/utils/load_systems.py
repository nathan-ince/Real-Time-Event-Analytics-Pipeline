"""
The primary focus of this module is a function to load system models from a config file.
"""

import json

from pathlib import Path
from pydantic import ValidationError

from pipeline.constants.paths import SYSTEMS_CONFIG_PATH
from pipeline.structs.system import System

class LoadSystemsError(Exception):
  title: str = "Load Systems Error"
  def __init__(self: "LoadSystemsError"): pass
  def get_title(self: "LoadSystemsError"): return LoadSystemsError.title

def load_systems() -> list[System]:
  try:
    with open(SYSTEMS_CONFIG_PATH) as file: content = json.load(file)
    return [System.model_validate(item) for item in content]
  except Exception as e:
    print("❌ Error Loading Systems", end="\n\n")
    if isinstance(e, FileNotFoundError):
      print("📙 File Not Found", end="\n\n")
      print(f"❓ Is this path correct? {str(SYSTEMS_CONFIG_PATH)}", end="\n\n")
    elif isinstance(e, ValidationError):
      print("📙 Validation Error", end="\n\n")
    else:
      print("📙 Exception", end="\n\n")
    raise LoadSystemsError() from e
