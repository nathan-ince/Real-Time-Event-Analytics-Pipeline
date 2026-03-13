"""
The primary focus of this module is a helper function to generate the current timestamp.
"""

from datetime import datetime
from zoneinfo import ZoneInfo

TZ_EASTERN = ZoneInfo("America/New_York")
def generate_current_timestamp() -> str:
  return datetime.now(TZ_EASTERN).isoformat(timespec="milliseconds")

__all__ = ["generate_current_timestamp"]
