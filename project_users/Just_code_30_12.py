import math

transactions = [
    {"id": 1, "ticker": "AAPL", "amount": 10, "price": 190.5},
    {"id": 2, "ticker": "TSLA", "amount": -5, "price": 250.0},
    {"id": 3, "ticker": "NVDA", "amount": 3, "price": 120.0},
    {"id": 4, "ticker": "msft", "amount": 0, "price": 410.0},
    {"id": 5, "ticker": "AMZN", "amount": 7, "price": 180.0},
]

#1
print("Транзакций:", len(transactions))
for transaction in transactions:
    if transaction['id'] ==3:
        print(f"Третья: {transaction['ticker']}")

#2
tran = 0
for transaction in transactions:
    if transaction['amount'] <= 0:
        tran += 1
print(f"Подозрительных: {tran}")

#3
sum_amount = 0
for transaction in transactions:
    if transaction['amount'] > 0:
        sum_amount += transaction['price'] * transaction['amount']
print(f"Стоимость покупок: {sum_amount}")

#4
max_price = transactions[0]
for transaction in transactions:
    if transaction['price'] > max_price['price']:
        max_price = transaction
print(f"Самая дорогая: {max_price['ticker']}, {max_price['price']}")

#5
ent = int(input())
for transaction in transactions:
    if transaction['id'] == ent:
        print(f"id {transaction['id']}: {transaction['ticker']}, amount {transaction['amount']}")

#6
per_page = 2
pages = math.ceil(len(transactions) / per_page)
last = len(transactions) % per_page
print(f"Страница: {pages}")
print(f"На последней: {last}")

#7
print(type(input("число: ")))   # ввести 5
print(10 / 5)
print(-17 % 5)
print(max("apple", "Zebra", "mango"))