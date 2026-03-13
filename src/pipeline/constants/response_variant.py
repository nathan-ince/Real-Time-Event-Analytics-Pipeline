"""
The primary focus of this module is to define response constants.

For some reason, since some values are identical, we need some kind of id for Python to distinguish them.
"""

from enum import Enum
from uuid import uuid4, UUID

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
