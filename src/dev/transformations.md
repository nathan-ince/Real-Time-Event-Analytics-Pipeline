# **Responsibilities**
- all debug logs
- all info logs
- all warning logs
- all error logs
- all http logs
- number of requests per second
- number of requests per minute


- requests per (maybe minute, maybe batch interval)
- distribution of http status codes
- distribution of http request methods
- distribution of most popular products



Nathan
- distribution of latency per endpoint 
- distribution of endpoint categories
- distribution of errors per endpoint
- distribution of http requests per address (heat map)



Jack
- request count per route
- request count per route + response status code
- request count per response status series (1xx, 2xx, ...)
- request count per country
- request count per ip

## **Buzzwords**

- actionable insights (alerts, anomolies, things that need immediate attention)

---

## **Ideas**

- all debug logs
- all info logs
- all warning logs
- all error logs

- all http logs

- number of requests per second
- number of requests per minute

- requests per (maybe minute, maybe batch interval)
  - `x-axis` = the last 10 or so intervals, FIFO
  - `y-axis` = auto-scale to the value of the largest interval at the given time

- distribution of most popular products
  - `x-axis` = [`product1`, `product2`, `product3`, `product4`, `product5`]
  - `y-axis` = number of requests

- distribution of http status codes (maybe `%`, maybe of the last `n` requests)
  - `x-axis` = [1xx, 2xx, 3xx, 4xx, 5xx]
  - `y-axis` = []

- distribution of http request methods
  - `x-axis` = [`GET`, `POST`, `DELETE`, `PATCH`, `PUT`]
  - `y-axis` = maybe of the last `n` requests, maybe `%` of all

  GET       60%
  POST     25%
  PATCH    10%
  DELETE   5$


- distribution of endpoint categories
  - `x-axis` = [Authentication, Cart, Server, Session, Validation]
  - `y-axis` = [1xx, 2xx, 3xx, 4xx, 5xx]

- distribution of http requests per address (heat map)
- distribution of http requests per country (heat map)

- distribution of errors per endpoint
    - `x-axis` = [`/api/v1/auth/`, `/api/v1/cart`, `ap/v1/products`, `api/v1/account`]
    - `y-axis` = total number of errors
    
- distribution of latency per endpoint
    - `x-axis` = [`/api/v1/auth/`, `/api/v1/cart`, `ap/v1/products`, `api/v1/account`]
    - `y-axis` = average latency
    
---

## **Final**

- Converting the nested fields into column levels -> easier filtering and dont have to search through nested structs



Later to do
(Anomalies -> multiple requests per IP address (brute-force))




---




