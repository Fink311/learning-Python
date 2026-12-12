1.
print ('Введите числа:')
a, b, c, d = int(input()), int(input()), int(input()), int(input())
left = max(a, b)
right = min(c, d)
match (left, right):
    case (l, r) if l < r:
        print ('Пересечений нет')
    case (l, r) if l == r:
        print (f'Точка {l}')
        print ('Длина пересечения: 0')
    case (l, r):
        print (f'Пересечение: [{r}, {l}]')
        print (f'Длина пересечения: {l - r}')

2.
print ('Введите числа:')
start1, end1, start2, end2 = int(input()), int(input()), int(input()), int(input())
left = max(start1, end1)
right = min(end2, start2)
match (left, right):
    case (l, r) if l < r:
        print ('NO')
    case (l, r) if l == r:
        print ('NO')
    case (l, r):
        print ('YES')

3.
duration = int(input('Минут на паркове: '))
hour = int(input('Час въезда: '))
match duration:
    case d if d <= 30:
        cost = 0
    case d if 30 < d <= 120:
        cost = 100
    case d if 120 < d <= 300:
        cost = 250
    case _:
        cost = 500
if hour <= 6 or 22 <= hour:
    cost = int(cost * 1.2)
print (f'Стоимость: {cost}₽')

4.
code = int(input())
match code:
    case 100:
        print ('Ошибка конфигурации')
    case 101:
        print ('Неизвестный параметр')
    case 102:
        print ('Некорректное значение')
    case 200:
        print ('Соединение установлено')
    case 201:
        print ('Соединение разорвано')
    case 300:
        print ('Ошибка авторизации')
    case 301:
        print ('Доступ запрещён')
    case 400:
        print ('Ошибка оборудования')
    case 500:
        print ('Критическая ошибка')
    case _:
        print ('Unknown error')

5.
distance = float(input('Расстояние до БС: '))
speed = int(input('Скорость: '))
match (distance, speed):
    case (d, s) if d <= 0.1 and s <= 100:
        print ('WIFI')
    case (d, s) if d <= 10 and s <= 150:
        print ('LTE')
    case (d, s) if d <= 2 and s <= 1000:
        print ('5G')
    case (d, s) if d <= 1000 and s <= 200:
        print ('SATELINE')
    case _:
        print ('Никак')

6.
a, b, c, d = int(input()), int(input()), int(input()), int(input())
if not (0 <= a <= 255 and 0 <= b <= 255 and 0 <= c <= 255 and 0 <= d <= 255):
    print ('INVALID')
else:
    if a == 127 and (b and c) == 0 and d == 1:
        print ('LOOPBACK')
    elif a == 0 and b == 0 and c == 0 and d == 0:
        print ('UNSPECIFIED')
    elif a in range (224, 240):
        print ('MULTICAST')
    elif a == 10 or (a == 172 and (b in range (16, 32))) or (a == 192 and b == 168):
        print ('PRIVATE')
    else:
        print ('PUBLIC')

7.
A, B, C, D = int(input()), int(input()), int(input()), int(input())
if A == 1 and D == 1:
    print ('CLOSED')
else:
    if (A == 1 and B == 0) or (C == 1 and D == 1):
        print ('OPEN')
    else:
        print ('CLOSED')

8.
letter1, num1, letter2, num2 = input(), int(input()), input(), int(input())
dx = ord(letter2) - ord(letter1)
dy = num2 - num1
match (dx, dy):
    case (d, e) if d == e and d != 0:
        print('YES')
    case (d, e) if d == -e:
        print('YES')
    case _:
        print('NO')