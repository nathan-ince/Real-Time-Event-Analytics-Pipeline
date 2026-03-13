"""
This file contains logic for simulating realistic API navigation.

There are two primary functions:
- map request to response
- map response to next request
"""

import random

from pipeline.constants.request_variant import RequestVariant
from pipeline.constants.response_variant import ResponseVariant

#######################################
### Helpers for Response to Request ###
#######################################

# We can mess around with the weights

# I tried to do set the weights based on what a user would do next given the response.

def choose_category() -> RequestVariant:
  values = [
    RequestVariant.ViewAllHats,
    RequestVariant.ViewAllPants,
    RequestVariant.ViewAllShirts,
    RequestVariant.ViewAllShoes,
    RequestVariant.ViewAllShorts,
    RequestVariant.ViewAllSocks,
    RequestVariant.ViewAllUnderwear
  ]
  weights = [5, 1, 1, 3, 1, 1, 1]
  return random.choices(values, weights)[0]

def from_home_page() -> RequestVariant:
  values = [
    RequestVariant.ViewAccountPage,
    RequestVariant.ViewProductsPage,
    RequestVariant.ViewCart
  ]
  weights = [10, 85, 5]
  return random.choices(values, weights)[0]

def from_account_page() -> RequestVariant:
  values = [
    RequestVariant.ViewHomePage,
    RequestVariant.ViewProductsPage,
    RequestVariant.ViewCart,
    RequestVariant.DeleteAccount,
    RequestVariant.DestroyAccountTokens
  ]
  weights = [30, 30, 5, 5, 20]
  return random.choices(values, weights)[0]

def from_cart_page() -> RequestVariant:
  values = [
    RequestVariant.ViewHomePage,
    RequestVariant.ViewProductsPage,
    RequestVariant.ViewAccountPage,
    RequestVariant.Checkout,
    RequestVariant.EmptyCart,
    RequestVariant.UpdateCartItem
  ]
  weights = [20, 20, 20, 20, 10, 10]
  return random.choices(values, weights)[0]

def from_products_page() -> RequestVariant:
  match random.choices(("home", "category", "account", "cart"), [5, 80, 5, 10])[0]:
    case "home": return RequestVariant.ViewHomePage
    case "category": return choose_category()
    case "account": return RequestVariant.ViewAccountPage
    case "cart": return RequestVariant.ViewCart

def from_category_page(product: RequestVariant) -> RequestVariant:
  match random.choices(("home", "products", "category", "product", "account", "cart"), [5, 5, 10, 70, 5, 5])[0]:
    case "home": return RequestVariant.ViewHomePage
    case "products": return RequestVariant.ViewProductsPage
    case "category": return choose_category()
    case "product": return product
    case "account": return RequestVariant.ViewAccountPage
    case "cart": return RequestVariant.ViewCart

def from_product_page() -> RequestVariant:
  match random.choices(("home", "products", "category", "account", "cart"), [5, 10, 65, 10, 10])[0]:
    case "home": return RequestVariant.ViewHomePage
    case "products": return RequestVariant.ViewProductsPage
    case "category": return choose_category()
    case "account": return RequestVariant.ViewAccountPage
    case "cart": return RequestVariant.ViewCart

###########################
### Response to Request ###
###########################

# There's nothing to tweak in this section (tweak the helpers above)

def choose_request(response: ResponseVariant) -> RequestVariant:
  match response:
    case ResponseVariant.GenerateSessionTokensSuccess:
      return RequestVariant.ViewHomePage
    case ResponseVariant.GenerateSessionTokensInternalServerError:
      return RequestVariant.GenerateSessionTokens

    case ResponseVariant.ExchangeSessionTokensSuccess:
      return RequestVariant.ViewHomePage
    case ResponseVariant.ExchangeSessionTokensInvalidSessionRefreshToken:
      return RequestVariant.GenerateSessionTokens
    case ResponseVariant.ExchangeSessionTokensInternalServerError:
      return RequestVariant.ExchangeSessionTokens

    case ResponseVariant.DestroySessionTokensSuccess:
      return RequestVariant.ViewHomePage
    case ResponseVariant.DestroySessionTokensInvalidSessionRefreshToken:
      return RequestVariant.GenerateSessionTokens
    case ResponseVariant.DestroySessionTokensInternalServerError:
      return RequestVariant.DestroySessionTokens

    case ResponseVariant.GenerateAccountTokensSuccess:
      return RequestVariant.ViewAccountPage
    case ResponseVariant.GenerateAccountTokensInvalidSessionAccessToken:
      return RequestVariant.ExchangeSessionTokens
    case ResponseVariant.GenerateAccountTokensInvalidAccountCredentials:
      return RequestVariant.GenerateAccountTokens
    case ResponseVariant.GenerateAccountTokensInternalServerError:
      return RequestVariant.GenerateAccountTokens

    case ResponseVariant.ExchangeAccountTokensSuccess:
      return RequestVariant.ViewAccountPage
    case ResponseVariant.ExchangeAccountTokensInvalidSessionAccessToken:
      return RequestVariant.ExchangeSessionTokens
    case ResponseVariant.ExchangeAccountTokensInvalidAccountRefreshToken:
      return RequestVariant.GenerateAccountTokens
    case ResponseVariant.ExchangeAccountTokensInternalServerError:
      return RequestVariant.ExchangeAccountTokens

    case ResponseVariant.DestroyAccountTokensSuccess:
      return RequestVariant.ViewHomePage
    case ResponseVariant.DestroyAccountTokensInvalidAccountRefreshToken:
      return RequestVariant.GenerateAccountTokens
    case ResponseVariant.DestroyAccountTokensInternalServerError:
      return RequestVariant.DestroyAccountTokens

    case ResponseVariant.CreateAccountStepOneSuccess:
      return RequestVariant.CreateAccountStepTwo
    case ResponseVariant.CreateAccountStepOneInvalidRequestBody:
      return RequestVariant.CreateAccountStepOne
    case ResponseVariant.CreateAccountStepOneInternalServerError:
      return RequestVariant.CreateAccountStepOne

    case ResponseVariant.CreateAccountStepTwoSuccess:
      return RequestVariant.ViewAccountPage
    case ResponseVariant.CreateAccountStepTwoInvalidRequestBody:
      return RequestVariant.CreateAccountStepTwo
    case ResponseVariant.CreateAccountStepTwoInvalidCredentials:
      return RequestVariant.CreateAccountStepTwo
    case ResponseVariant.CreateAccountStepTwoInternalServerError:
      return RequestVariant.CreateAccountStepTwo
    
    case ResponseVariant.ViewHomePageSuccess:
      return from_home_page()
    case ResponseVariant.ViewHomePageInternalServerError:
      return RequestVariant.ViewHomePage
    
    case ResponseVariant.ViewAccountPageSuccess:
      return from_account_page()
    case ResponseVariant.ViewAccountPageInvalidAccountAccessToken:
      return RequestVariant.ExchangeAccountTokens
    case ResponseVariant.ViewAccountPageInternalServerError:
      return RequestVariant.ViewAccountPage

    case ResponseVariant.DeleteAccountSuccess:
      return RequestVariant.ViewHomePage
    case ResponseVariant.DeleteAccountInvalidAccountAccessToken:
      return RequestVariant.ExchangeAccountTokens
    case ResponseVariant.DeleteAccountInternalServerError:
      return RequestVariant.DeleteAccount

    case ResponseVariant.ViewProductsPageSuccess:
      return from_products_page()
    case ResponseVariant.ViewProductsPageInternalServerError:
      return RequestVariant.ViewProductsPage

    case ResponseVariant.ViewAllHatsSuccess:
      return from_category_page(RequestVariant.ViewSpecificHat)
    case ResponseVariant.ViewAllHatsInternalServerError:
      return RequestVariant.ViewAllHats

    case ResponseVariant.ViewAllPantsSuccess:
      return from_category_page(RequestVariant.ViewSpecificPants)
    case ResponseVariant.ViewAllPantsInternalServerError:
      return RequestVariant.ViewAllPants

    case ResponseVariant.ViewAllShirtsSuccess:
      return from_category_page(RequestVariant.ViewSpecificShirt)
    case ResponseVariant.ViewAllShirtsInternalServerError:
      return RequestVariant.ViewAllShirts

    case ResponseVariant.ViewAllShoesSuccess:
      return from_category_page(RequestVariant.ViewSpecificShoes)
    case ResponseVariant.ViewAllShoesInternalServerError:
      return RequestVariant.ViewAllShoes

    case ResponseVariant.ViewAllShortsSuccess:
      return from_category_page(RequestVariant.ViewSpecificShorts)
    case ResponseVariant.ViewAllShortsInternalServerError:
      return RequestVariant.ViewAllShorts

    case ResponseVariant.ViewAllSocksSuccess:
      return from_category_page(RequestVariant.ViewSpecificSocks)
    case ResponseVariant.ViewAllSocksInternalServerError:
      return RequestVariant.ViewAllSocks

    case ResponseVariant.ViewAllUnderwearSuccess:
      return from_category_page(RequestVariant.ViewSpecificUnderwear)
    case ResponseVariant.ViewAllUnderwearInternalServerError:
      return RequestVariant.ViewAllUnderwear

    case ResponseVariant.ViewSpecificHatSuccess:
      return from_product_page()
    case ResponseVariant.ViewSpecificHatInternalServerError:
      return RequestVariant.ViewSpecificHat

    case ResponseVariant.ViewSpecificPantsSuccess:
      return from_product_page()
    case ResponseVariant.ViewSpecificPantsInternalServerError:
      return RequestVariant.ViewSpecificPants

    case ResponseVariant.ViewSpecificShirtSuccess:
      return from_product_page()
    case ResponseVariant.ViewSpecificShirtInternalServerError:
      return RequestVariant.ViewSpecificShirt

    case ResponseVariant.ViewSpecificShoesSuccess:
      return from_product_page()
    case ResponseVariant.ViewSpecificShoesInternalServerError:
      return RequestVariant.ViewSpecificShoes

    case ResponseVariant.ViewSpecificShortsSuccess:
      return from_product_page()
    case ResponseVariant.ViewSpecificShortsInternalServerError:
      return RequestVariant.ViewSpecificShorts

    case ResponseVariant.ViewSpecificSocksSuccess:
      return from_product_page()
    case ResponseVariant.ViewSpecificSocksInternalServerError:
      return RequestVariant.ViewSpecificSocks

    case ResponseVariant.ViewSpecificUnderwearSuccess:
      return from_product_page() 
    case ResponseVariant.ViewSpecificUnderwearInternalServerError:
      return RequestVariant.ViewSpecificUnderwear

    case ResponseVariant.ViewCartSuccess:
      return from_cart_page()
    case ResponseVariant.ViewCartInvalidAccountAccessToken:
      return RequestVariant.ExchangeAccountTokens
    case ResponseVariant.ViewCartInternalServerError:
      return RequestVariant.ViewCart

    case ResponseVariant.EmptyCartSuccess:
      return RequestVariant.ViewCart
    case ResponseVariant.EmptyCartInvalidAccountAccessToken:
      return RequestVariant.ExchangeAccountTokens
    case ResponseVariant.EmptyCartInternalServerError:
      return RequestVariant.EmptyCart

    case ResponseVariant.AddCartItemSuccess:
      return RequestVariant.ViewProductsPage
    case ResponseVariant.AddCartItemInvalidQuantity:
      return RequestVariant.AddCartItem
    case ResponseVariant.AddCartItemInvalidAccountAccessToken:
      return RequestVariant.ExchangeAccountTokens
    case ResponseVariant.AddCartItemProductNotFound:
      return RequestVariant.ViewProductsPage
    case ResponseVariant.AddCartItemInternalServerError:
      return RequestVariant.AddCartItem

    case ResponseVariant.UpdateCartItemSuccess:
      return RequestVariant.ViewCart
    case ResponseVariant.UpdateCartItemInvalidQuantity:
      return RequestVariant.UpdateCartItem
    case ResponseVariant.UpdateCartItemInvalidAccountAccessToken:
      return RequestVariant.ExchangeAccountTokens
    case ResponseVariant.UpdateCartItemProductNotFound:
      return RequestVariant.ViewCart
    case ResponseVariant.UpdateCartItemInternalServerError:
      return RequestVariant.UpdateCartItem

    case ResponseVariant.CheckoutSuccess:
      return RequestVariant.ViewHomePage
    case ResponseVariant.CheckoutEmptyCart:
      return RequestVariant.ViewCart
    case ResponseVariant.CheckoutInvalidPayment:
      return RequestVariant.Checkout
    case ResponseVariant.CheckoutInvalidAccountAccessToken:
      return RequestVariant.ExchangeAccountTokens
    case ResponseVariant.CheckoutProductNotFound:
      return RequestVariant.ViewCart
    case ResponseVariant.CheckoutInternalServerError:
      return RequestVariant.Checkout

###########################
### Request to Response ###
###########################

# We can mess around with the weights

# I tried to do:
  # A total of 5% for all 5xx
  # A total of 5% for all 4xx

# For the responses that have 2xx, 4xx, and 5xx, it's 90%, 5%, and 5%
# For the responses that only have 2xx and 5xx, it's 95% and 5%

def choose_response(request: RequestVariant) -> ResponseVariant:
  match request:
    case RequestVariant.GenerateSessionTokens:
      values = [
        ResponseVariant.GenerateSessionTokensSuccess,
        ResponseVariant.GenerateSessionTokensInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ExchangeSessionTokens:
      values = [
        ResponseVariant.ExchangeSessionTokensSuccess,
        ResponseVariant.ExchangeSessionTokensInvalidSessionRefreshToken,
        ResponseVariant.ExchangeSessionTokensInternalServerError
      ]
      weights = [90, 5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.DestroySessionTokens:
      values = [
        ResponseVariant.DestroySessionTokensSuccess,
        ResponseVariant.DestroySessionTokensInvalidSessionRefreshToken,
        ResponseVariant.DestroySessionTokensInternalServerError
      ]
      weights = [90, 5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.GenerateAccountTokens:
      values = [
        ResponseVariant.GenerateAccountTokensSuccess,
        ResponseVariant.GenerateAccountTokensInvalidSessionAccessToken,
        ResponseVariant.GenerateAccountTokensInvalidAccountCredentials,
        ResponseVariant.GenerateAccountTokensInternalServerError
      ]
      weights = [90, 2.5, 2.5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ExchangeAccountTokens:
      values = [
        ResponseVariant.ExchangeAccountTokensSuccess,
        ResponseVariant.ExchangeAccountTokensInvalidSessionAccessToken,
        ResponseVariant.ExchangeAccountTokensInvalidAccountRefreshToken,
        ResponseVariant.ExchangeAccountTokensInternalServerError
      ]
      weights = [90, 2.5, 2.5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.DestroyAccountTokens:
      values = [
        ResponseVariant.DestroyAccountTokensSuccess,
        ResponseVariant.DestroyAccountTokensInvalidAccountRefreshToken,
        ResponseVariant.DestroyAccountTokensInternalServerError
      ]
      weights = [90, 5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.CreateAccountStepOne:
      values = [
        ResponseVariant.CreateAccountStepOneSuccess,
        ResponseVariant.CreateAccountStepOneInvalidRequestBody,
        ResponseVariant.CreateAccountStepOneInternalServerError
      ]
      weights = [90, 5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.CreateAccountStepTwo:
      values = [
        ResponseVariant.CreateAccountStepTwoSuccess,
        ResponseVariant.CreateAccountStepTwoInvalidRequestBody,
        ResponseVariant.CreateAccountStepTwoInvalidCredentials,
        ResponseVariant.CreateAccountStepTwoInternalServerError
      ]
      weights = [90, 2.5, 2.5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.DeleteAccount:
      values = [
        ResponseVariant.DeleteAccountSuccess,
        ResponseVariant.DeleteAccountInvalidAccountAccessToken,
        ResponseVariant.DeleteAccountInternalServerError
      ]
      weights = [90, 5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewHomePage:
      values = [
        ResponseVariant.ViewHomePageSuccess,
        ResponseVariant.ViewHomePageInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewAccountPage:
      values = [
        ResponseVariant.ViewAccountPageSuccess,
        ResponseVariant.ViewAccountPageInvalidAccountAccessToken,
        ResponseVariant.ViewAccountPageInternalServerError
      ]
      weights = [90, 5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewProductsPage:
      values = [
        ResponseVariant.ViewProductsPageSuccess,
        ResponseVariant.ViewProductsPageInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewAllHats:
      values = [
        ResponseVariant.ViewAllHatsSuccess,
        ResponseVariant.ViewAllHatsInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewAllPants:
      values = [
        ResponseVariant.ViewAllPantsSuccess,
        ResponseVariant.ViewAllPantsInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewAllShirts:
      values = [
        ResponseVariant.ViewAllShirtsSuccess,
        ResponseVariant.ViewAllShirtsInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewAllShoes:
      values = [
        ResponseVariant.ViewAllShoesSuccess,
        ResponseVariant.ViewAllShoesInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewAllShorts:
      values = [
        ResponseVariant.ViewAllShortsSuccess,
        ResponseVariant.ViewAllShortsInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewAllSocks:
      values = [
        ResponseVariant.ViewAllSocksSuccess,
        ResponseVariant.ViewAllSocksInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewAllUnderwear:
      values = [
        ResponseVariant.ViewAllUnderwearSuccess,
        ResponseVariant.ViewAllUnderwearInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewSpecificHat:
      values = [
        ResponseVariant.ViewSpecificHatSuccess,
        ResponseVariant.ViewSpecificHatInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewSpecificPants:
      values = [
        ResponseVariant.ViewSpecificPantsSuccess,
        ResponseVariant.ViewSpecificPantsInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewSpecificShirt:
      values = [
        ResponseVariant.ViewSpecificShirtSuccess,
        ResponseVariant.ViewSpecificShirtInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewSpecificShoes:
      values = [
        ResponseVariant.ViewSpecificShoesSuccess,
        ResponseVariant.ViewSpecificShoesInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewSpecificShorts:
      values = [
        ResponseVariant.ViewSpecificShortsSuccess,
        ResponseVariant.ViewSpecificShortsInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewSpecificSocks:
      values = [
        ResponseVariant.ViewSpecificSocksSuccess,
        ResponseVariant.ViewSpecificSocksInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewSpecificUnderwear:
      values = [
        ResponseVariant.ViewSpecificUnderwearSuccess,
        ResponseVariant.ViewSpecificUnderwearInternalServerError
      ]
      weights = [95, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.ViewCart:
      values = [
        ResponseVariant.ViewCartSuccess,
        ResponseVariant.ViewCartInvalidAccountAccessToken,
        ResponseVariant.ViewCartInternalServerError
      ]
      weights = [90, 5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.EmptyCart:
      values = [
        ResponseVariant.EmptyCartSuccess,
        ResponseVariant.EmptyCartInvalidAccountAccessToken,
        ResponseVariant.EmptyCartInternalServerError
      ]
      weights = [90, 5, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.AddCartItem:
      values = [
        ResponseVariant.AddCartItemSuccess,
        ResponseVariant.AddCartItemInvalidQuantity,
        ResponseVariant.AddCartItemProductNotFound,
        ResponseVariant.AddCartItemInvalidAccountAccessToken,
        ResponseVariant.AddCartItemInternalServerError
      ]
      weights = [90, 5/3, 5/3, 5/3, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.UpdateCartItem:
      values = [
        ResponseVariant.UpdateCartItemSuccess,
        ResponseVariant.UpdateCartItemInvalidQuantity,
        ResponseVariant.UpdateCartItemProductNotFound,
        ResponseVariant.UpdateCartItemInvalidAccountAccessToken,
        ResponseVariant.UpdateCartItemInternalServerError
      ]
      weights = [90, 5/3, 5/3, 5/3, 5]
      return random.choices(values, weights)[0]
    case RequestVariant.Checkout:
      values = [
        ResponseVariant.CheckoutSuccess,
        ResponseVariant.CheckoutEmptyCart,
        ResponseVariant.CheckoutInvalidPayment,
        ResponseVariant.CheckoutProductNotFound,
        ResponseVariant.CheckoutInvalidAccountAccessToken,
        ResponseVariant.CheckoutInternalServerError
      ]
      weights = [90, 1.25, 1.25, 1.25, 1.25, 5]
      return random.choices(values, weights)[0]
