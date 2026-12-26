# URLs/Endpoints
# Domain
# Path/Endpoint
# Query Parameter

# https://services.odata.org/V3/Northwind/Northwind.svc/

# Request -> Type/Method, Path, Body, Headers
# Response -> Status code, Body, Headers

# Types of Request : GET(Read), POST(Create), DELETE, PUT(Update), PATCH(Update)
# Status code: 204 -> updated, 200 -> OK, 201 -> Created, 401 -> Unauthorized, 404 -> Not found, 500 -> Internal Server error
# 502 -> Bad gateway

# ex API : Tweater API, Weather API, Google MAP API


import requests

# url="https://services.odata.org/V3/Northwind/Northwind.svc/"

url="https://services.odata.org/V3/Northwind/Northwind.svc/Products(1)?format=json"

response=requests.get(url)

print("Status code:", response.status_code)
print("Content-Type:", response.headers.get("Content-Type"))

data=response.json()
# print("Post title:", data["title"])
print(data)