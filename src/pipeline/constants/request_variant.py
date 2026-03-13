"""
The primary focus of this module is to define request constants.
"""

from enum import Enum

from pipeline.constants.request_method import Method

class RequestVariant(Enum):
  GenerateSessionTokens = ("Generate Session Tokens", "/api/v1/auth/session/bootstrap", Method.POST)
  ExchangeSessionTokens = ("Exchange Session Tokens", "/api/v1/auth/session/exchange", Method.POST)
  DestroySessionTokens = ("Destroy Session Tokens", "/api/v1/auth/session/destroy", Method.POST)
  GenerateAccountTokens = ("Generate Account Tokens", "/api/v1/auth/account/login", Method.POST)
  ExchangeAccountTokens = ("Exchange Account Tokens", "/api/v1/auth/account/refresh", Method.POST)
  DestroyAccountTokens = ("Destroy Account Tokens", "/api/v1/auth/account/logout", Method.POST)
  CreateAccountStepOne = ("Create Account Step One", "/api/v1/accounts/register/step-one", Method.POST)
  CreateAccountStepTwo = ("Create Account Step Two", "/api/v1/accounts/register/step-two", Method.POST)
  ViewHomePage = ("View Home Page", "/api/v1/home", Method.GET)
  ViewAccountPage = ("View Account Page", "/api/v1/account", Method.GET)
  DeleteAccount = ("Delete Account", "/api/v1/account", Method.DELETE)
  ViewProductsPage = ("View Products Page", "/api/v1/products", Method.GET)
  ViewAllHats = ("View All Hats", "/api/v1/products/hats", Method.GET)
  ViewAllPants = ("View All Pants", "/api/v1/products/pants", Method.GET)
  ViewAllShirts = ("View All Shirts", "/api/v1/products/shirts", Method.GET)
  ViewAllShoes = ("View All Shoes", "/api/v1/products/shoes", Method.GET)
  ViewAllShorts = ("View All Shorts", "/api/v1/products/shorts", Method.GET)
  ViewAllSocks = ("View All Socks", "/api/v1/products/socks", Method.GET)
  ViewAllUnderwear = ("View All Underwear", "/api/v1/products/underwear", Method.GET)
  ViewSpecificHat = ("View Specific Hat", r"/api/v1/products/hats/{id}", Method.GET)
  ViewSpecificPants = ("View Specific Pants", r"/api/v1/products/pants/{id}", Method.GET)
  ViewSpecificShirt = ("View Specific Shirt", r"/api/v1/products/shirts/{id}", Method.GET)
  ViewSpecificShoes = ("View Specific Shoes", r"/api/v1/products/shoes/{id}", Method.GET)
  ViewSpecificShorts = ("View Specific Shorts", r"/api/v1/products/shorts/{id}", Method.GET)
  ViewSpecificSocks = ("View Specific Socks", r"/api/v1/products/socks/{id}", Method.GET)
  ViewSpecificUnderwear = ("View Specific Underwear", r"/api/v1/products/underwear/{id}", Method.GET)
  ViewCart = ("View Cart", "/api/v1/cart", Method.GET)
  EmptyCart = ("Empty Cart", "/api/v1/cart", Method.DELETE)
  AddCartItem = ("Add Cart Item", "/api/v1/cart", Method.POST)
  UpdateCartItem = ("Update Cart Item", "/api/v1/cart", Method.PATCH)
  Checkout = ("Checkout", "/api/v1/checkout", Method.POST)

  def __init__(self: "RequestVariant", title: str, address: str, method: Method):
    self.title = title
    self.address = address
    self.method = method
