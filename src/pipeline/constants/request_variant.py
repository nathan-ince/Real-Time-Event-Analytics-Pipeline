"""
The primary focus of this module is to define request constants.
"""

from enum import Enum

from pipeline.constants.request_method import RequestMethod

class RequestVariant(Enum):
  GenerateSessionTokens = ("Generate Session Tokens", "/api/v1/auth/session/bootstrap", RequestMethod.POST)
  ExchangeSessionTokens = ("Exchange Session Tokens", "/api/v1/auth/session/exchange", RequestMethod.POST)
  DestroySessionTokens = ("Destroy Session Tokens", "/api/v1/auth/session/destroy", RequestMethod.POST)
  GenerateAccountTokens = ("Generate Account Tokens", "/api/v1/auth/account/login", RequestMethod.POST)
  ExchangeAccountTokens = ("Exchange Account Tokens", "/api/v1/auth/account/refresh", RequestMethod.POST)
  DestroyAccountTokens = ("Destroy Account Tokens", "/api/v1/auth/account/logout", RequestMethod.POST)
  CreateAccountStepOne = ("Create Account Step One", "/api/v1/accounts/register/step-one", RequestMethod.POST)
  CreateAccountStepTwo = ("Create Account Step Two", "/api/v1/accounts/register/step-two", RequestMethod.POST)
  ViewHomePage = ("View Home Page", "/api/v1/home", RequestMethod.GET)
  ViewAccountPage = ("View Account Page", "/api/v1/account", RequestMethod.GET)
  DeleteAccount = ("Delete Account", "/api/v1/account", RequestMethod.DELETE)
  ViewProductsPage = ("View Products Page", "/api/v1/products", RequestMethod.GET)
  ViewAllHats = ("View All Hats", "/api/v1/products/hats", RequestMethod.GET)
  ViewAllPants = ("View All Pants", "/api/v1/products/pants", RequestMethod.GET)
  ViewAllShirts = ("View All Shirts", "/api/v1/products/shirts", RequestMethod.GET)
  ViewAllShoes = ("View All Shoes", "/api/v1/products/shoes", RequestMethod.GET)
  ViewAllShorts = ("View All Shorts", "/api/v1/products/shorts", RequestMethod.GET)
  ViewAllSocks = ("View All Socks", "/api/v1/products/socks", RequestMethod.GET)
  ViewAllUnderwear = ("View All Underwear", "/api/v1/products/underwear", RequestMethod.GET)
  ViewSpecificHat = ("View Specific Hat", r"/api/v1/products/hats/{id}", RequestMethod.GET)
  ViewSpecificPants = ("View Specific Pants", r"/api/v1/products/pants/{id}", RequestMethod.GET)
  ViewSpecificShirt = ("View Specific Shirt", r"/api/v1/products/shirts/{id}", RequestMethod.GET)
  ViewSpecificShoes = ("View Specific Shoes", r"/api/v1/products/shoes/{id}", RequestMethod.GET)
  ViewSpecificShorts = ("View Specific Shorts", r"/api/v1/products/shorts/{id}", RequestMethod.GET)
  ViewSpecificSocks = ("View Specific Socks", r"/api/v1/products/socks/{id}", RequestMethod.GET)
  ViewSpecificUnderwear = ("View Specific Underwear", r"/api/v1/products/underwear/{id}", RequestMethod.GET)
  ViewCart = ("View Cart", "/api/v1/cart", RequestMethod.GET)
  EmptyCart = ("Empty Cart", "/api/v1/cart", RequestMethod.DELETE)
  AddCartItem = ("Add Cart Item", "/api/v1/cart", RequestMethod.POST)
  UpdateCartItem = ("Update Cart Item", "/api/v1/cart", RequestMethod.PATCH)
  Checkout = ("Checkout", "/api/v1/checkout", RequestMethod.POST)

  def __init__(self: "RequestVariant", title: str, address: str, method: RequestMethod):
    self.title = title
    self.address = address
    self.method = method
