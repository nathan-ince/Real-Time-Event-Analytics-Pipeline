import builtins

from typing import Generic, TypeVar

# Flexible Exception

R = TypeVar("R", bound=str)

class FlexException(Exception, Generic[R]):
  def __init__(self: "FlexException", trace: list[str], reason: R, message: str, **details):
    self.trace: list[str] = trace
    self.reason = reason
    self.message = message
    self.details = details
  def print(self: "FlexException"):
    builtins.print(self.message, end="\n\n")
    builtins.print(f"📙 {' → '.join(self.trace)}", end="\n\n")
