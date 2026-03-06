# Import Modules

from faker import Faker

from helpers.utils.generate_current_timestamp import generate_current_timestamp

from helpers.generators.http_outcomes import http_outcomes
from helpers.generators.logging_levels import logging_levels

from pipeline.enums.log_level import LogLevel

from pipeline.models.system import System

# Continue

fake = Faker()

log_level_tuple = LogLevel.get_value_tuple()


def generate_level_and_message():
    level = fake.random_element(log_level_tuple)
    message = fake.random_element(logging_levels[level])
    return level, message


def generate_request(system: System, method: str, address: str):
  return {
    "timestamp": generate_current_timestamp(),
    "address": address,
    "method": method,
    "ip": system["ip"],
    "country": system["country"],
    "region": system["region"],
    "cookies": None,
    "headers": {
      "user-agent": [system["user_agent"]]
    },
    "parameters": None,
  }


def generate_response(system: System, status: int):
    return {
        "timestamp": generate_current_timestamp(),
        "status": status,
        "cookies": None,
        "headers": {
          "user-agent": [system["user_agent"]]
        },
    }


def generate_http_log(system: System):
    method, address = fake.random_element(list(http_outcomes.keys()))
    outcome = fake.random_element(http_outcomes[(method, address)])

    request = generate_request(system, method, address)

    http = {
        "latency": fake.random_int(min= 20, max=500),
        "request": request,
        "response":  generate_response(system, outcome["status"])
    }

    return {
        "timestamp": generate_current_timestamp(),
        "version": 1,
        "message": outcome["message"],
        "level": outcome["level"], 
        "tags": None,
        "request_id": None,
        "session_id": None,
        "account_id": None,
        "http": http
  }

def generate_non_http_log():
    level, message = generate_level_and_message()

    return {
        "timestamp": generate_current_timestamp(),
        "version": 1,
        "message": message,
        "level": level, 
        "tags": None,
        "request_id": None,
        "session_id": None,
        "account_id": None,
        "http": None
  }


# The Main Function

def generate_log(system: System):
    include_http = fake.boolean(chance_of_getting_true=50)

    if include_http:
        return generate_http_log(system)
    else:
        return generate_non_http_log()

  