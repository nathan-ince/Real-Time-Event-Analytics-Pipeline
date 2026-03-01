# Import Modules

import sys

from typing import Literal, NoReturn

from pipeline.constants.systems_json_file_path import SYSTEMS_JSON_FILE_PATH
from pipeline.models.system import System
from pipeline.utils.get_systems import get_systems
from pipeline.utils.print_systems import print_systems

# Verify Systems File Path

def verify_systems_file_path():
  key = input(f"Is this the correct path for the systems configuration file? → '{SYSTEMS_JSON_FILE_PATH}' → (y/n) → ")
  if key != "y":
    print(f"You did not enter 'y' → You entered '{key}' → Please try again when you are ready.", end="\n\n")
    sys.exit(0)
  if key == "y":
    print(f"You entered '{key}' → Proceeding", end="\n\n")

# Load Systems

def load_systems() -> list[System]:
  print("Loading Systems → ", end="")
  result = get_systems(path := SYSTEMS_JSON_FILE_PATH)
  if result["success"] is False:
    print("Failure")
    match result["reason"]:
      case "file was not found": print(f"reason = {result['reason']} :: path = {str(path)}", end="\n\n")
      case "item is not a file": print(f"reason = {result['reason']} :: path = {str(path)}", end="\n\n")
      case "object is not a list": print(f"reason = {result['reason']} :: actual = {str(result['actual'])} :: path = {str(path)}", end="\n\n")
      case "object is not a dictionary": print(f"reason = {result['reason']} :: actual = {str(result['actual'])} :: index = {str(result['index'])} :: path = {str(path)}", end="\n\n")
      case "object is missing attributes": print(f"reason = {result['reason']} :: missing = {str(result['missing'])} :: index = {str(result['index'])} :: path = {str(path)}", end="\n\n")
      case "unknown exception":
        print(f"reason = {result['reason']} :: exception = {str(result['exception'].__class__.__name__)} :: path = {str(path)}")
        print(result["exception"], end="\n\n")
    sys.exit(1)
  print("Success", end="\n\n")
  return result["systems"]

# Stop Pipeline Gracefully

def stop_pipeline_gracefully(code: Literal[0, 1]) -> NoReturn: # NoReturn enables proper type narrowing
  print("Pipeline Stopped Gracefully", end="\n\n")
  sys.exit(code) # 0 = success :: 1 = failure

# Start Pipeline

def start_pipeline():
  print("Pipeline Started", end="\n\n")
  stop_pipeline_gracefully(0)

# Execute

if __name__ == "__main__":
  print()
  verify_systems_file_path() # 1a → not necessary → can be commented out
  systems = load_systems() # 1b → necessary
  print_systems(systems) # 1c → not necessary → can be commented out
  start_pipeline() # 2a → doesn't do anything yet
