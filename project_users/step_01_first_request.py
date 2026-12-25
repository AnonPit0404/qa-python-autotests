import requests

base_url = "https://jsonplaceholder.typicode.com"
response = requests.get(f"{base_url}/users/999")

print(response.status_code)
print(response.json())
if response.status_code == 200:
    print(f"OK: пользователь получен, код {response.status_code}")
else:
    print(f"Ошибка: url: {response.url}, код {response.status_code}")


response = requests.get(f"{base_url}/users/2")
print(response.status_code)
print(response.json())


response = requests.get(f"{base_url}/posts/1")
print(response.status_code)
print(response.json())
if response.status_code == 200:
    print(f"ok, code: {response.status_code}")
else:
    print(f"Error: {response.url}, {response.status_code}")


response = requests.get(f"{base_url}/todos/999")
print(response.status_code)
print(response.json())
if response.status_code == 200:
    print(f"ok, code: {response.status_code}")
else:
    print(f"Error fuck my duck))), {response.url} {response.status_code}, {response.json()}")