## **Standard Logs**

#### **Schema 1**

{
  "timestamp": "timestamptz (ISO 8601)",
  "level": "DEBUG | INFO | WARNING | ERROR",
  "message": "str",

  "tags": ["str"],

  "requestId": "uuid | null",
  "sessionId": "uuid | null",
  "accountId": "uuid | null",
  "accountName": "str | null",

  "error": "str | null",

  "http": {
    "latencyMilliseconds": "int",
    "request": {
      "timestamp": "timestamptz",
      "address": "str",
      "method": "GET | POST | PATCH | DELETE",
      "ip": "str",
      "country": "str",
      "region": "str | null",
      "headers": "dict[str, str]",
      "query": "dict[str, str]",
      "pathParams": "dict[str, str]",
      "body": "dict[str, Unknown] | null"
    },
    "response": {
      "timestamp": "timestamptz",
      "status": "int",
      "headers": "dict[str, str]",
      "body": "dict[str, Unknown] | null"
    }
  } | null
}



Standard log:
{
  "timestamp": "",
  "level": "INFO",
  "message": "Cache warmed",
  "service": "ecommerce-api",
  "environment": "dev",
  "tags": ["system"],
  "trace": { "requestId": "uuid", "sessionId": null, "accountId": null, "accountName": null }
}

Error log:
{
  "timestamp": "",
  "level": "ERROR",
  "message": "Unhandled exception",
  "service": "ecommerce-api",
  "environment": "dev",
  "tags": ["error"],
  "trace": { "requestId": "uuid", "sessionId": "uuid", "accountId": "uuid", "accountName": "str" },
  "error": { "type": "ValueError", "message": "Invalid quantity", "stack": "str", "code": "INVALID_QUANTITY" }
}

Http request/response log:
{
  "timestamp": "",
  "level": "INFO",
  "message": "HTTP request completed",
  "service": "ecommerce-api",
  "environment": "dev",
  "tags": ["http", "request"],
  "trace": { "requestId": "uuid", "sessionId": "uuid", "accountId": "uuid", "accountName": "str" },
  "http": {
    "latencyMs": 42,
    "request": { "": "" },
    "response": { "": "" }
  },
  "event": { "type": "http", "entity": "CartItem", "entityId": "uuid", "action": "updated" }
}