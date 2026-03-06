http_outcomes = {
    ("POST", "/api/v1/auth/session/bootstrap"): [
        {"status": 201, "message": "Session Created", "level": "INFO"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("POST", "/api/v1/auth/session/exchange"): [
        {"status": 200, "message": "Session Token Exchanged", "level": "INFO"},
        {"status": 401, "message": "Invalid Session Token", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("POST", "/api/v1/auth/session/destroy"): [
        {"status": 200, "message": "Session Destroyed", "level": "INFO"},
        {"status": 401, "message": "Invalid Session Token", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("POST", "/api/v1/auth/account/login"): [
        {"status": 200, "message": "Account Logged In", "level": "INFO"},
        {"status": 401, "message": "Invalid Session Token", "level": "WARNING"},
        {"status": 401, "message": "Invalid Account Credentials", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("POST", "/api/v1/auth/account/refresh"): [
        {"status": 200, "message": "Account Tokens Refreshed", "level": "INFO"},
        {"status": 401, "message": "Invalid Session Token", "level": "WARNING"},
        {"status": 401, "message": "Invalid Account Refresh Token", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("POST", "/api/v1/auth/account/logout"): [
        {"status": 200, "message": "Account Logged Out", "level": "INFO"},
        {"status": 401, "message": "Invalid Session Token", "level": "WARNING"},
        {"status": 401, "message": "Invalid Account Refresh Token", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("GET", "/api/v1/home"): [
        {"status": 200, "message": "Homepage Retrieved", "level": "INFO"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("GET", "/api/v1/products"): [
        {"status": 200, "message": "Products Retrieved", "level": "INFO"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("GET", "/api/v1/products/{id}"): [
        {"status": 200, "message": "Product Retrieved", "level": "INFO"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("GET", "/api/v1/cart"): [
        {"status": 200, "message": "Cart Retrieved", "level": "INFO"},
        {"status": 401, "message": "Unauthorized", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("DELETE", "/api/v1/cart"): [
        {"status": 200, "message": "Cart Emptied", "level": "INFO"},
        {"status": 401, "message": "Unauthorized", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("POST", "/api/v1/cart/items"): [
        {"status": 200, "message": "Item Added", "level": "INFO"},
        {"status": 401, "message": "Unauthorized", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("PATCH", "/api/v1/cart/items/{id}"): [
        {"status": 200, "message": "Product Updated", "level": "INFO"},
        {"status": 400, "message": "Invalid Quantity", "level": "WARNING"},
        {"status": 404, "message": "Item Not Found", "level": "WARNING"},
        {"status": 401, "message": "Unauthorized", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("DELETE", "/api/v1/cart/items/{id}"): [
        {"status": 200, "message": "Product Deleted", "level": "INFO"},
        {"status": 404, "message": "Item Not Found", "level": "WARNING"},
        {"status": 401, "message": "Unauthorized", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("GET", "/api/v1/account"): [
        {"status": 200, "message": "Account Retrieved", "level": "INFO"},
        {"status": 401, "message": "Unauthorized", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
    ("POST", "/api/v1/checkout"): [
        {"status": 201, "message": "Order Placed", "level": "INFO"},
        {"status": 400, "message": "Invalid Payment", "level": "WARNING"},
        {"status": 401, "message": "Unauthorized", "level": "WARNING"},
        {"status": 500, "message": "Internal Server Error", "level": "ERROR"},
    ],
}