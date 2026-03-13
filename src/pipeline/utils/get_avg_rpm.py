"""
The primary focus of this module is to determine the average requests per minute for a system.
"""

import random

MINIMUM_AVERAGE_REQUESTS_PER_MINUTE = 4
MAXIMUM_AVERAGE_REQUESTS_PER_MINUTE = 20

def get_avg_rpm() -> int:
  """
  This function will generate a random integer to determine the approximate number requests per second for a system.

  The returned integer will be in the provided range (inclusive on both ends)
  """
  return random.randint(MINIMUM_AVERAGE_REQUESTS_PER_MINUTE, MAXIMUM_AVERAGE_REQUESTS_PER_MINUTE)
