
---

## **Table of Contents**

| Address | Method | Purpose |
| - | - | - |
| `/api/v1/auth/session/bootstrap` | `POST` | to get a session token |
| `/api/v1/auth/session/exchange` | `POST` | to get a session token |
| `/api/v1/auth/session/destroy` | `POST` | to destroy a session / delete session tokens |
| `/api/v1/auth/account/login` | `POST` | to get a pair of account tokens (access & refresh) |
| `/api/v1/auth/account/refresh` | `POST` | to get a pair of account tokens (access & refresh) |
| `/api/v1/auth/account/logout` | `POST` | to logout / delete account tokens |

---

## **`POST` ➜ `/api/v1/session/bootstrap`**

#### **Request Body**

``` python
{}
```

#### **Request Headers**

``` python
{}
```

#### **Response Body**

``` python
{
  "sessionToken": str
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
| - | - |
| `201` | Session Created |
| `500` | Internal Server Error |

---

## **`POST` ➜ `/api/v1/auth/session/exchange`**

#### **Request Body**

``` python
{}
```

#### **Request Headers**

``` python
{
  "sessionToken": str
}
```

#### **Response Body**

``` python
{
  "sessionToken": str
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
| - | - |
| `201` | Session Exchanged |
| `401` | Invalid Session Token |
| `500` | Internal Server Error |

---

## **`POST` ➜ `/api/v1/auth/session/destroy`**

#### **Request Body**

``` python
{}
```

#### **Request Headers**

``` python
{
  "sessionToken": str
}
```

#### **Response Body**

``` python
{}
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
| - | - |
| `201` | Session Destroyed |
| `401` | Invalid Session Token |
| `500` | Internal Server Error |

---

## **`POST` ➜ `/api/v1/auth/account/login`**

#### **Request Body**

``` python
{
  "email": str,
  "password": str
}
```

#### **Request Headers**

``` python
{
  "sessionToken": str
}
```

#### **Response Body**

``` python
{
  "accountAccessToken": str,
  "accountRefreshToken": str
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
| - | - |
| `201` | Account Logged In |
| `401` | Invalid Session Token |
| `401` | Invalid Account Credentials |
| `500` | Internal Server Error |

---

## **`POST` ➜ `/api/v1/auth/account/refresh`**

#### **Request Body**

``` python
{}
```

#### **Request Headers**

``` python
{
  "sessionToken": str,
  "accountAccessToken": str
}
```

#### **Response Body**

``` python
{
  "accountAccessToken": str,
  "accountRrefreshToken": str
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
| - | - |
| `201` | Account Logged In |
| `401` | Invalid Session Token |
| `401` | Invalid Account Refresh Token |
| `500` | Internal Server Error |

---

## **`POST` ➜ `/api/v1/auth/account/logout`**

#### **Request Body**

``` python
{}
```

#### **Request Headers**

``` python
{
  "sessionToken": str,
  "accountRefreshToken": str
}
```

#### **Response Body**

``` python
{}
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
| - | - |
| `201` | Account Logged In |
| `401` | Invalid Session Token |
| `401` | Invalid Account Refresh Token |
| `500` | Internal Server Error |

---
