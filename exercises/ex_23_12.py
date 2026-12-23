import math

age = int(input())
print(age+1)

posts = 47
per_page = 10
print(math.ceil(posts/per_page))
# Надо посчитать -13 % 4
# Формула -13/4=-3.25
# -13 -4*(-4)=-13+16=3
# -13//4 = -3.25 округляем влево всегда, тоесть -4
print(-13%4)
print(-13//4)

for i in range(1, 11, 3):
    print(i)

email = input()
if '@' in email:
    print(f'Email {email} принят')
else:
    print(f'Ошибка: в {email} нет @')

email = input()
if '@' in email:
    print(f'Email {email} принят')
else:
    print(f'Ошибка: в {email} нет @')