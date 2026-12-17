ticker = 'AAPL'
price = float(327.68)
quantity = int(10)
is_active = bool(True)
print(type(ticker))
print(type(price))
print(type(quantity))
print(type(is_active))

total = price * quantity
print(total)

print(10/4, 10//4, 10%4, sep='\n')

print('Бумага ', ticker, ': ', quantity, ' шт. по ', price, ' $, итого ', total, ' $', sep='')

print('Сколько купить?')
n = int(input())
print('Покупаем', n, 'шт.')

change = float(-1.5)
if change > 0 :
    print('рост')
elif change < 0 :
    print('падение')
else:
    print('без изменений')

is_logged = bool(True)
has_subscription = bool(False)
if is_logged==True and has_subscription==True :
    print('Доступ к платному посту')
else:
    print('Нужна подписка')



for i in range(1,6):
    print('Запрос номер', i, ' отправлен', sep='')
for i in range(0, 21, 5):
    print(i, sep='\n')

name = 'Tyrian Trade'
print(len(name))
length = max(len('AAPL'), len('GOOGL'), len('MA'))
print(length)

email = "anon@tyrian.com"
if "@" in email :
    print('Email похож на настоящий')
else:
    print('Нет @')