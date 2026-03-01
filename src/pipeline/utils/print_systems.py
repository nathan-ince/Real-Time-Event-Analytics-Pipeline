# Import Modules

from pipeline.models.system import System

# Print Systems
def print_systems(systems: list[System]) -> None:
  print(t := "Systems")
  print(t := "-"*len(t))
  for index in range(len(systems)):
    print(f"{index + 1} → {systems[index]}")
  print(t, end="\n\n")
