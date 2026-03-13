"""
The primary focus of this module is to define a model for products.
"""

from pydantic import BaseModel

class Product(BaseModel):
  id: str
  name: str
