# Import Modules

from enum import Enum

# Flexible Enum

class FlexEnum(Enum):

  @classmethod
  def get_value_tuple(cls) -> tuple:
    return tuple(x.value for x in cls)
  
  @classmethod
  def get_value_set(cls) -> set:
    return set(x.value for x in cls)

# Flexible String Enum

class FlexStringEnum(str, FlexEnum):

  @classmethod
  def get_value_tuple(cls) -> tuple[str, ...]:
    return tuple(x.value for x in cls)
  
  @classmethod
  def get_value_set(cls) -> set[str]:
    return set(x.value for x in cls)

# Flexible List Enum

class FlexStringListEnum(list[str], FlexEnum):

  @classmethod
  def get_value_tuple(cls) -> tuple[list[str], ...]:
    return tuple(x.value for x in cls)
  
  @classmethod
  def get_value_set(cls) -> set[list[str]]:
    return set(x.value for x in cls)
