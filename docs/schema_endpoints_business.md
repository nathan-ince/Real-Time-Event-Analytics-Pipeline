

## **Table of Contents**

| Address | Method | Purpose |
| - | - | - |
| `/api/v1/home` | `GET` | to view the homepage |
| `/api/v1/products` | `GET` | to view all products |
| `/api/v1/products/{id}` | `GET` | to view specific product |
| `/api/v1/cart` | `GET` | to view cart |
| `/api/v1/cart` | `DELETE` | to empty cart |
| `/api/v1/cart/items` | `POST` | to add new item to cart |
| `/api/v1/cart/items/{id}` | `PATCH` | to update specific item in cart (change quantity) |
| `/api/v1/cart/items/{id}` | `DELETE` | to remove specific item from cart |
| `/api/v1/account` | `GET` | to view account |
| `/api/v1/checkout` | `POST` | to purchase product |

----------------------------------------------------------------------------------

## **Entities**

#### **Product**

``` python
{
  "Product": {
    "id": str,      
    "name": str,
    "price": float,
    "category": str
  }
}
```

#### **Cart**

``` python
{
  "Cart": {
    "cart_id": str,   
    "user_id": str,
    "items": list[CartItem],
    "total_amount": float,
    "updated_at": str
  }
}
```

#### **Cart item**

``` python
{
  "CartItem": {
    "id": str,
    "product_id": str,
    "quantity": int,
    "unit_price": float
  }
}
```

#### **Account**

``` python
{
  "Account": {
    "user_id": str,
    "username": str,
    "email": str,
    "created_at": str
  }
}
```

#### **Order**

``` python
{
  "Order": {
    "order_id": str,
    "user_id": str,
    "cart_id": str,
    "total_amount": float,
    "payment_method": str,
    "shipping_location": str,
    "status": str,
    "purchased_at": str
  }
}
```

#### **Checkout request**

``` python
{
  "CheckoutRequest": {
    "cart_id": str,
    "payment_method": str,
    "shipping_location": str
  }
}
```

----------------------------------------------------------------------------------

## **`GET` ➜ `/api/v1/home`**

#### **Response Body**

``` python
{
  "categories": list[str]
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `200` | Homepage Retrieved |
| `500` | Internal Server Error |

----------------------------------------------------------------------------------

## **`GET` ➜ `/api/v1/cart`**

#### **Response Body**

``` python
{
  "cart": Cart
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `200` | Cart Retrieved |
| `401` | Unauthorized |
| `500` | Internal Server Error |

----------------------------------------------------------------------------------

## **`DELETE` ➜ `/api/v1/cart`**

#### **Response Body**

``` python
{
  "message": str
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `200` | Cart Emptied |
| `401` | Unauthorized |
| `500` | Internal Server Error |

----------------------------------------------------------------------------------

## **`POST` ➜ `/api/v1/cart/items`**

#### **Request Body**

``` python
{
  "product_id": str,
  "quantity": int
}
```

#### **Response Body**

``` python
{
  "cart_item": CartItem
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `200` | Item Added |
| `401` | Unauthorized |
| `500` | Internal Server Error |

----------------------------------------------------------------------------------

## **`PATCH` ➜ `/api/v1/cart/items/{id}`**

#### **Request Body**

``` python
{
  "quantity": int
}
```

#### **Response Body**

``` python
{
  "cart_item": CartItem
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `200` | Product updated |
| `400` | Invalid quantity |
| `404` | Item Not Found |
| `401` | Unauthorized |
| `500` | Internal Server Error |

----------------------------------------------------------------------------------

## **`DELETE` ➜ `/api/v1/cart/items/{id}`**


#### **Response Body**

``` python
{
  "message": str
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `200` | Product deleted |
| `404` | Item Not Found |
| `401` | Unauthorized |
| `500` | Internal Server Error |

----------------------------------------------------------------------------------

## **`GET` ➜ `/api/v1/products`**

#### **Response Body**

``` python
{
  "products": list[Product]
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `200` | Products Retrieved |
| `500` | Internal Server Error |

----------------------------------------------------------------------------------

## **`GET` ➜ `/api/v1/products/{id}`**

#### **Response Body**

``` python
{
  "product": Product
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `200` | Product Retrieved |
| `500` | Internal Server Error |

----------------------------------------------------------------------------------

## **`GET` ➜ `/api/v1/account`**

#### **Response Body**

``` python
{
  "account": Account
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `200` | Account Retrieved |
| `401` | Unauthorized |
| `500` | Internal Server Error |

----------------------------------------------------------------------------------

## **`POST` ➜ `/api/v1/checkout`**

#### **Request Body**

``` python
{
  "checkout_request": CheckoutRequest
}
```

#### **Response Body**

``` python
{
  "order": Order
}
```

#### **Response Headers**

``` python
{
  "X-Request-ID": str,
  "X-Request-Timestamp": str,
  "X-Response-Timestamp": str,
  "X-Latency-Milliseconds": int
}
```

#### **Possible Responses**

| Code | Message |
| `201` | Order placed |
| `400` | Invalid payment |
| `401` | Unauthorized |
| `500` | Internal Server Error |
