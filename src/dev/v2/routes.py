""""""

from enum import Enum, StrEnum
from uuid import uuid4, UUID

class Method(StrEnum):
  GET = "GET"
  POST = "POST"
  PUT = "PUT"
  PATCH = "PATCH"
  DELETE = "DELETE"
  HEAD = "HEAD"
  OPTIONS = "OPTIONS"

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

  def __init__(self: "RequestVariant", title: str, address: str, method: Method, id: str = str(uuid4())):
    self.id = id
    self.title = title
    self.address = address
    self.method = method

class ResponseVariant(Enum):
  GenerateSessionTokensSuccess = ("Success", 200, uuid4())
  GenerateSessionTokensInternalServerError = ("Internal Server Error", 500, uuid4())

  ExchangeSessionTokensSuccess = ("Success", 200, uuid4())
  ExchangeSessionTokensInvalidSessionRefreshToken = ("Invalid Session Refresh Token", 401, uuid4())
  ExchangeSessionTokensInternalServerError = ("Internal Server Error", 500, uuid4())

  DestroySessionTokensSuccess = ("Success", 200, uuid4())
  DestroySessionTokensInvalidSessionRefreshToken = ("Invalid Session Refresh Token", 401, uuid4())
  DestroySessionTokensInternalServerError = ("Internal Server Error", 500, uuid4())

  GenerateAccountTokensSuccess = ("Success", 200, uuid4())
  GenerateAccountTokensInvalidSessionAccessToken = ("Invalid Session Access Token", 401, uuid4())
  GenerateAccountTokensInvalidAccountCredentials = ("Invalid Account Credentials", 401, uuid4())
  GenerateAccountTokensInternalServerError = ("Internal Server Error", 500, uuid4())

  ExchangeAccountTokensSuccess = ("Success", 200, uuid4())
  ExchangeAccountTokensInvalidSessionAccessToken = ("Invalid Session Access Token", 401, uuid4())
  ExchangeAccountTokensInvalidAccountRefreshToken = ("Invalid Account Refresh Token", 401, uuid4())
  ExchangeAccountTokensInternalServerError = ("Internal Server Error", 500, uuid4())

  DestroyAccountTokensSuccess = ("Success", 200, uuid4())
  DestroyAccountTokensInvalidAccountRefreshToken = ("Invalid Account Refresh Token", 401, uuid4())
  DestroyAccountTokensInternalServerError = ("Internal Server Error", 500, uuid4())

  CreateAccountStepOneSuccess = ("Success", 200, uuid4())
  CreateAccountStepOneInvalidRequestBody = ("Invalid Request Body", 400, uuid4())
  CreateAccountStepOneInternalServerError = ("Internal Server Error", 500, uuid4())

  CreateAccountStepTwoSuccess = ("Success", 201, uuid4())
  CreateAccountStepTwoInvalidRequestBody = ("Invalid Request Body", 400, uuid4())
  CreateAccountStepTwoInvalidCredentials = ("Invalid Credentials", 401, uuid4())
  CreateAccountStepTwoInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewHomePageSuccess = ("Success", 200, uuid4())
  ViewHomePageInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewAccountPageSuccess = ("Success", 200, uuid4())
  ViewAccountPageInvalidAccountAccessToken = ("Invalid Account Access Token", 401, uuid4())
  ViewAccountPageInternalServerError = ("Internal Server Error", 500, uuid4())

  DeleteAccountSuccess = ("Success", 200, uuid4())
  DeleteAccountInvalidAccountAccessToken = ("Invalid Account Access Token", 401, uuid4())
  DeleteAccountInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewProductsPageSuccess = ("Success", 200, uuid4())
  ViewProductsPageInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewAllHatsSuccess = ("Success", 200, uuid4())
  ViewAllHatsInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewAllPantsSuccess = ("Success", 200, uuid4())
  ViewAllPantsInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewAllShirtsSuccess = ("Success", 200, uuid4())
  ViewAllShirtsInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewAllShoesSuccess = ("Success", 200, uuid4())
  ViewAllShoesInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewAllShortsSuccess = ("Success", 200, uuid4())
  ViewAllShortsInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewAllSocksSuccess = ("Success", 200, uuid4())
  ViewAllSocksInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewAllUnderwearSuccess = ("Success", 200, uuid4())
  ViewAllUnderwearInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewSpecificHatSuccess = ("Success", 200, uuid4())
  ViewSpecificHatInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewSpecificPantsSuccess = ("Success", 200, uuid4())
  ViewSpecificPantsInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewSpecificShirtSuccess = ("Success", 200, uuid4())
  ViewSpecificShirtInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewSpecificShoesSuccess = ("Success", 200, uuid4())
  ViewSpecificShoesInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewSpecificShortsSuccess = ("Success", 200, uuid4())
  ViewSpecificShortsInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewSpecificSocksSuccess = ("Success", 200, uuid4())
  ViewSpecificSocksInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewSpecificUnderwearSuccess = ("Success", 200, uuid4())
  ViewSpecificUnderwearInternalServerError = ("Internal Server Error", 500, uuid4())

  ViewCartSuccess = ("Success", 200, uuid4())
  ViewCartInvalidAccountAccessToken = ("Invalid Account Access Token", 401, uuid4())
  ViewCartInternalServerError = ("Internal Server Error", 500, uuid4())

  EmptyCartSuccess = ("Success", 200, uuid4())
  EmptyCartInvalidAccountAccessToken = ("Invalid Account Access Token", 401, uuid4())
  EmptyCartInternalServerError = ("Internal Server Error", 500, uuid4())

  AddCartItemSuccess = ("Success", 200, uuid4())
  AddCartItemInvalidQuantity = ("Invalid Quantity", 400, uuid4())
  AddCartItemInvalidAccountAccessToken = ("Invalid Account Access Token", 401, uuid4())
  AddCartItemProductNotFound = ("Product Not Found", 404, uuid4())
  AddCartItemInternalServerError = ("Internal Server Error", 500, uuid4())

  UpdateCartItemSuccess = ("Success", 200, uuid4())
  UpdateCartItemInvalidQuantity = ("Invalid Quantity", 400, uuid4())
  UpdateCartItemInvalidAccountAccessToken = ("Invalid Account Access Token", 401, uuid4())
  UpdateCartItemProductNotFound = ("Product Not Found", 404, uuid4())
  UpdateCartItemInternalServerError = ("Internal Server Error", 500, uuid4())

  CheckoutSuccess = ("Success", 200, uuid4())
  CheckoutEmptyCart = ("Empty Cart", 400, uuid4())
  CheckoutInvalidPayment = ("Invalid Payment", 400, uuid4())
  CheckoutInvalidAccountAccessToken = ("Invalid Account Access Token", 401, uuid4())
  CheckoutProductNotFound = ("Product Not Found", 404, uuid4())
  CheckoutInternalServerError = ("Internal Server Error", 500, uuid4())

  def __init__(self: "ResponseVariant", title: str, status: int, id: UUID):
    self.id = id
    self.title = title
    self.status = status
