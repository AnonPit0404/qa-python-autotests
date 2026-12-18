import math

name = "AAPL"
num = 3
price = 187.5
print(f"{name}: {num} шт. по {price}, итого {price*num}")

base_url = 'https://jsonplaceholder.typicode.com'
user_id = int(input())
url=(f"{base_url}/users/{user_id}")
print(url)

posts = 47
per_page = 10
print(f"Страниц: {math.ceil(posts/per_page)}")

print(math.sqrt(81))