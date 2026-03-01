# Import Modules

from datetime import datetime
from zoneinfo import ZoneInfo

# Generate Current Timestamp

TZ_EASTERN = ZoneInfo("America/New_York")
def generate_current_timestamp() -> str:
  return datetime.now(TZ_EASTERN).isoformat(timespec="milliseconds")
