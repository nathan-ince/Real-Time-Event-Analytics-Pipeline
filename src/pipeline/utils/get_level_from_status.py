"""
The primary focus of this module is a function to determine the appropriate log level based on an http response status code.
"""

from pipeline.constants.log_level import LogLevel

def get_level_from_status(status: int):
  f = (status // 100)
  if f == 1: return LogLevel.INFO
  elif f == 2: return LogLevel.INFO
  elif f == 3: return LogLevel.INFO
  elif f == 4: return LogLevel.WARNING
  elif f == 5: return LogLevel.ERROR
  else: return None
