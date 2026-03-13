"""
The primary focus of this module is to define request method constants.
"""

from enum import StrEnum

class RequestMethod(StrEnum):
  GET = "GET"
  POST = "POST"
  PUT = "PUT"
  PATCH = "PATCH"
  DELETE = "DELETE"
  HEAD = "HEAD"
  OPTIONS = "OPTIONS"
