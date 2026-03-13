"""
The primary focus of this module is two functions that generate server startup/shutdown logs.
"""

import random

from helpers.utils.generate_current_timestamp import generate_current_timestamp
from pipeline.constants.log_level import LogLevel

STARTUP_FAILURE_RATE = 1/20

def get_startup_logs() -> list:
  logs = [
    { "timestamp": generate_current_timestamp(), "version": 1, "message": "Starting Application on Port 8080", "level": LogLevel.INFO.value }
  ]
  if random.random() < STARTUP_FAILURE_RATE:
    logs.append({ "timestamp": generate_current_timestamp(), "version": 1, "message": "Error Starting Application on Port 8080", "level": LogLevel.ERROR.value })
    logs.append({ "timestamp": generate_current_timestamp(), "version": 1, "message": "Restarting Application on Port 8080", "level": LogLevel.INFO.value })
  logs.append({ "timestamp": generate_current_timestamp(), "version": 1, "message": "Application Started on Port 8080", "level": LogLevel.INFO.value })
  return logs

def get_shutdown_logs() -> list:
  return [
    { "timestamp": generate_current_timestamp(), "version": 1, "message": "Stopping Application on Port 8080", "level": LogLevel.INFO.value },
    { "timestamp": generate_current_timestamp(), "version": 1, "message": "Application Stopped on Port 8080", "level": LogLevel.INFO.value }
  ]
