"""
The primary focus of this module is a function to determine the minimum and maximum delay between events for a system.
"""

VARIANCE_FACTOR = 0.8

def get_event_delay(avg_rpm: int) -> tuple[float, float]:
  min_delay = (avg := (60 / avg_rpm)) - (VARIANCE_FACTOR * avg)
  max_delay = (avg := (60 / avg_rpm)) + (VARIANCE_FACTOR * avg)
  return min_delay, max_delay
