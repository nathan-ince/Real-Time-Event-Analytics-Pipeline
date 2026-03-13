"""
The primary focus of this module is to define log level constants.
"""

from enum import Enum

class LogLevel(str, Enum):
  DEBUG = "DEBUG"
  INFO = "INFO"
  WARNING = "WARNING"
  ERROR = "ERROR"
