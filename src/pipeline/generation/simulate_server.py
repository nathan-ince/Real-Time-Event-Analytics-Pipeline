# Import Modules

import random

from helpers.utils.generate_current_timestamp import generate_current_timestamp

from pipeline.enums.log_level import LogLevel

# Configuration
STARTUP_FAILURE_RATE = 1/20

# Simulate Startup
def simulate_startup() -> list:
  logs = [
    { "timestamp": generate_current_timestamp(), "version": 1, "message": "Starting Application on Port 8080", "level": LogLevel.INFO.value }
  ]
  if random.random() < STARTUP_FAILURE_RATE:
    logs.append({ "timestamp": generate_current_timestamp(), "version": 1, "message": "Error Starting Application on Port 8080", "level": LogLevel.ERROR.value })
    logs.append({ "timestamp": generate_current_timestamp(), "version": 1, "message": "Restarting Application on Port 8080", "level": LogLevel.INFO.value })
  logs.append({ "timestamp": generate_current_timestamp(), "version": 1, "message": "Application Started on Port 8080", "level": LogLevel.INFO.value })
  return logs

# Simulate Shutdown
def simulate_shutdown() -> list:
  return [
    { "timestamp": generate_current_timestamp(), "version": 1, "message": "Stopping Application on Port 8080", "level": LogLevel.INFO.value },
    { "timestamp": generate_current_timestamp(), "version": 1, "message": "Application Stopped on Port 8080", "level": LogLevel.INFO.value }
  ]
