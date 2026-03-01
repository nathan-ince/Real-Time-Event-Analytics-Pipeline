
---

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

---

## **Entities**

#### **Product**

``` python
{
  "id": str,      
  "name": str,
  "price": float,
  "category": str
}
```

#### **Cart item**

``` python
{
  "id": str,   
  "product_id": str,
  "quantity": int,
  "price": float
}
```

#### **Checkout item**

``` python
{
  "cart_id": str,
  "payment_method": str,
  "shipping_location" str:
}
```

---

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

---


## **`GET` ➜ `/api/v1/products{id}`**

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

---



## **`GET` ➜ `/api/v1/profile`**

#### **Response Body**

``` python
{
  "profile": Product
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
| `200` | Profile Retrieved |
| `500` | Internal Server Error |

---
