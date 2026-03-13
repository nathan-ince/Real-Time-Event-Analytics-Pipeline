"""
The primary focus of this module is to define a model that represents the current state of a system.
"""

class SystemState:
  def __init__(self: "SystemState", is_active: bool = False):
    self.is_active = is_active
