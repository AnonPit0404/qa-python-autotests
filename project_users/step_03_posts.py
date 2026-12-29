import requests

base_url = "https://jsonplaceholder.typicode.com"
response = requests.get(f"{base_url}/posts")
posts = response.json()
print(f"Всего постов: {len(posts)}")

count = 0
for post in posts:
    if post['userId'] == 1:
        count += 1
print(f"Постов у userId 1: {count}")

longest = posts[0]
for post in posts:
    if len(post['title']) > len(longest['title']):
        longest = post
print(f"Самый длинный заголовок: {longest['title']}")
print(f"Длина: {len(longest['title'])}, id поста: {longest['id']}")