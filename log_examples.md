## **Standard Logs**

#### **Schema 1**

```
{
  "timestamp": timestamptz (ISO 8601),
  "message": str,
  "level": "DEBUG" | "INFO" | "WARNING"
}
```

#### **Schema 1.1**

```
{
  "timestamp": timestamptz (ISO 8601),
  "message": str,
  "level": "ERROR",
  "error": str
}
```

---

## **Standard Logs - Correlated to HTTP Request**

#### **Schema 2**

```
{
  "timestamp": timestamptz (ISO 8601),
  "message": str,
  "level": enum("DEBUG", "INFO", "WARNING", "ERROR")
  "tags": ["request"]
  "requestId": uuid
}
```

- All endpoints require session token, except the endpoint to get a session token.
- Endpoint to get a session token = /api/auth/session

#### **Schema 3**

```
{
  "timestamp": timestamptz (ISO 8601),
  "message": str,
  "level": enum("DEBUG", "INFO", "WARNING", "ERROR")
  "tags": ["request", "session"]
  "requestId": uuid
  "sessionId": uuid
}
```

- For authenticated sessions, but the user is not logged into their account (any endpoints that don't require you to be logged in)

#### **Schema 4**

```
{
  "timestamp": timestamptz (ISO 8601),
  "message": str,
  "level": enum("DEBUG", "INFO", "WARNING", "ERROR")
  "tags": ["request", "session", "account"]
  "requestId": uuid
  "sessionId": uuid
  "accountId": uuid
  "accountName": str
}
```

- For an authenticated users/accounts

---

## **HTTP Logs**

#### **Schema 7 (for Schema 4)**

```
{
  "timestamp": timestamptz (ISO 8601),
  "message": str,
  "level": enum("DEBUG", "INFO", "WARNING", "ERROR"),
  "tags": ["http", "request", "session", "account"],
  "requestId": uuid,
  "sessionId": uuid,
  "accountId": uuid,
  "accountName": str
  "http": {
    "latency": int,
    "request": {
      "timestamp": timestamptz (ISO 8601),
      "address": "/api/native/v1/sessions",
      "method": "POST",
      "ip": str,
      "country": str,
      "region": str,
      "cookies": dict[str, Unknown],
      "headers": dict[str, Unknown],
      "parameters": dict[str, Unknown]
    },
    "response": {
      "timestamp": timestamptz (ISO 8601),
      "status": int (1xx, 2xx, 3xx, 4xx, 5xx),
      "cookies": dict[str, Unknown],
      "headers": dict[str, Unknown]
    }
  }
}
```

---

## **Additional Information**

**http.request.headers depending on schema**
- "x-session-token": "REDACTED",
- "x-account-access-token": "REDACTED"

**http.request.headers candidates**
- "accept": "application/json",
- "content-length": int,
- "content-type": "application/json",
- "host": "app.example.com:8080",
- "user-agent": str,

**user-agent example:** "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"

**cookies**
- we don't have to use/generate any
- values should be mostly "REDACTED

**headers**
- "X-" is a prefix to some header names, a convention to indicate custom headers
- definitely useful

**parameters**
- are the key-value pairs from request body, url parameters, query parameters
- values should be mostly "REDACTED"
- some can be not redacted if we want to process

**http.response.headers candidates**
- "Content-Type": "application/json; charset=utf-8",
- "X-Request-ID": uuid,
- "X-Request-Timestamp": timestamptz (ISO 8601),
- "X-Response-Timestamp": timestamptz (ISO 8601),
- "X-Latency": int

---
