"""
The target of this module is a simple helper function that can be used to print any exception.
"""

import traceback

def print_exception(e: Exception):
  traceback.print_exception(e)

__all__ = ["print_exception"]
