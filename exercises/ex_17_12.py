import math

ticker = 'AAPL'
price = 327.68
quantity = 10
is_active = True
print(ticker, type(ticker))
print(price, type(price))
print(quantity, type(quantity))
print(is_active, type(is_active))

total = price * quantity
print(total)

print(10/4, 10//4, 10%4, sep='\n')

print('Бумага ', ticker, ': ', quantity, ' шт. по ', price, ' $, итого ', total, ' $', sep='')

print('Сколько купить?')
n = int(input())
print('Покупаем', n, 'шт.')
print(type(n))

change = float(-1.5)
if change > 0 :
    print('рост')
elif change < 0 :
    print('падение')
else:
    print('без изменений')

is_logged = True
has_subscription = False
if is_logged and has_subscription :
    print('Доступ к платному посту')
else:
    print('Нужна подписка')



for i in range(1,6):
    print('Запрос номер', i, ' отправлен', sep='')
for i in range(0, 21, 5):
    print(i, sep='\n')

name = 'Tyrian Trade'
print(len(name))
length = max('AAPL', 'GOOGL', 'MA', key=len)
print(length)

email = "anon@tyrian.com"
if "@" in email :
    print('Email похож на настоящий')
else:
    print('Нет @')

ticker = 'AAPL'
price = 327.68
quantity = 10
print(f"Бумага {ticker}: {quantity} шт. по {price} $, итого {price * quantity} $")

for i in range(1,6):
    print(f"Запрос №{i} отправлен")

print(math.sqrt(16))
print(math.ceil(2.1))