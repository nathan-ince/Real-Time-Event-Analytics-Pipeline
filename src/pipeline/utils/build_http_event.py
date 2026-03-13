"""
The primary focus of this module is to build an http log event for Kafka.
"""

import random

from uuid import uuid4

from helpers.utils.generate_current_timestamp import generate_current_timestamp

from pipeline.constants.log_level import LogLevel
from pipeline.structs.system import System
from pipeline.constants.request_variant import RequestVariant
from pipeline.constants.response_variant import ResponseVariant
from pipeline.utils.get_level_from_status import get_level_from_status

def build_request_section(system: System, request: RequestVariant, address: str | None = None):
  return {
    "timestamp": generate_current_timestamp(),
    "title": request.title,
    "address": address if address is not None else request.address,
    "method": request.method.value,
    "ip": system.ip,
    "country": system.country,
    "region": system.region,
    "cookies": None,
    "headers": {
      "user-agent": [system.user_agent]
    },
    "parameters": None,
  }

def build_response_section(response: ResponseVariant):
  return {
    "timestamp": generate_current_timestamp(),
    "title": response.title,
    "status": response.status,
    "cookies": None,
    "headers": None
  }

def build_http_event(
  system: System,
  request: RequestVariant,
  response: ResponseVariant,
  address: str | None = None
):
  request_section = build_request_section(system, request, address)
  response_section = build_response_section(response)

  http = {
    "latency": random.randint(20, 500),
    "request": request_section,
    "response": response_section
  }

  level = get_level_from_status(response.status)
  message = "This is a sentence that we can generate for the logs."
  if level == None:
    level = LogLevel.DEBUG
    message = "We received an unexpected status code."

  return {
    "timestamp": generate_current_timestamp(),
    "version": 1,
    "message": message,
    "level": level.value,
    "tags": ["http"],
    "request_id": str(uuid4()),
    "session_id": None,
    "account_id": None,
    "http": http
  }
