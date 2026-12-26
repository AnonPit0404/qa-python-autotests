import requests

base_url = "https://jsonplaceholder.typicode.com"
response = requests.get(f"{base_url}/users")
if response.status_code == 200:
    print(f"OK, код {response.status_code}")
else:
    print(f"Ошибка: {response.url}, код {response.status_code}")

users = response.json()
print(f"Пользователей: {len(users)}")

for user in users:
    print(f"{user['name']} - {user['email']}")

for user in users:
    if user['id'] == 2:
        print(f"id 2: {user['email']}")