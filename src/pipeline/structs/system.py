"""
The primary focus of this module is to define a model for systems.
"""

from pydantic import BaseModel

class System(BaseModel):
  ip: str
  country: str
  region: str
  user_agent: str 
