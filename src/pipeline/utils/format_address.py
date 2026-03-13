"""
The primary focus of this module is a function to format an http request address, replacing dynamic url segments.
"""

import random

from pipeline.constants.request_variant import RequestVariant
from pipeline.structs.gen_config import GenConfig

def format_address(config: GenConfig, request: RequestVariant):
  address = request.address
  match request:
    case RequestVariant.ViewSpecificHat:
      address = request.address.format(
        id=random.choices(config.inventory.hats, config.popularity.hats)[0].id
      )
    case RequestVariant.ViewSpecificPants:
      address = request.address.format(
        id=random.choices(config.inventory.pants, config.popularity.pants)[0].id
      )
    case RequestVariant.ViewSpecificShirt:
      address = request.address.format(
        id=random.choices(config.inventory.shirts, config.popularity.shirts)[0].id
      )
    case RequestVariant.ViewSpecificShoes:
      address = request.address.format(
        id=random.choices(config.inventory.shoes, config.popularity.shoes)[0].id
      )
    case RequestVariant.ViewSpecificShorts:
      address = request.address.format(
        id=random.choices(config.inventory.shorts, config.popularity.shorts)[0].id
      )
    case RequestVariant.ViewSpecificSocks:
      address = request.address.format(
        id=random.choices(config.inventory.socks, config.popularity.socks)[0].id
      )
    case RequestVariant.ViewSpecificUnderwear:
      address = request.address.format(
        id=random.choices(config.inventory.underwear, config.popularity.underwear)[0].id
      )
  return address
