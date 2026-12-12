1.
s = input('Введите строку: ')
letters = ""
for x in s:
    if x.isalpha():
        letters += x
print(letters)

2.
N = int(input('Введите высоту ёлочки: '))
w = 0
for x in range (1, N + 1):
    print (' ' * (N - x) + '#' * (2 * x - 1))
    w += 1
print (' ' * (w - 1) + '#' + ' ' * (w - 1))

3.
N, k, s, x = int(input('Введите N: ')), 0, [], 1
while x <= N:
    s = list(str(x))
    if x == sum(int(a)**len(str(x)) for a in s):
        k += 1
    s.clear ()
    x += 1
print (k)

4.
text = list(input('Введите строку: '))
word = list(input ('Введите слово: '))
result = ''
for x in word:
    if x in text:
        result = result + x
        text.remove(x)
word = ''.join(word)
if result == word:
    print ('True')
else:
    print ('False')

5.
import random
secret = random.randint(1,100)
print ('Загаданное программой число для проверки: ', secret)
while True:
    guess = int(input("Введите число: "))
    if guess == secret:
        break
    elif guess > secret:
        print('Меньше')
    else:
        print('Больше')
print ('Угадал!')

6.
message = str(input('Введите сообщение: '))
choice = int(input('Выберите действие (1-11): '))
match choice:
    case 1:
        if message == message[::-1]:
            print ('Сообщение является палиндромом!')
        else:
            print ('Сообщение не является палиндромом')
    case 2:
        a = ['a', 'e', 'i', 'o', 'u']
        if all(x not in message for x in a):
            print ('Гласных нет')
        else:
            print (sum(1 for x in message.lower() if x in a))
    case 3:
        numbers = ''
        for x in message:
            if x.isdigit():
                numbers += x
        if numbers == '':
            print ('Чисел нет')
        else:
            print (numbers)
    case 4:
        letters = ''
        for x in message:
            if x.isalpha():
                letters += x
        if letters == '':
            print ('Букв нет')
        else:
            print (letters)
    case 5:
        print (message[::-1])
    case 6:
        print(message.upper())
    case 7:
        print(message.lower())
    case 8:
        print (message.replace(' ', '_'))
    case 9:
        if message.find('@') < message.find('.'):
            print ('Это email')
        else:
            print ('Это не email лол')
    case 10:
        if message.find('@') < message.find('.'):
            ind = message.find('@')
            print (message[ind:])
        else:
            print ('Это не email лол')
    case 11:
        print ('Выход??')
    case _:
        print ('Ошибка')

7.
email = str(input('Email: '))
password = str(input('Пароль: '))

print ('')

passwordnum = ''
for x in password:
    if x.isdigit():
        passwordnum += x

passwordup = ''
for x in password:
    if x.isupper():
        passwordup += x

passwordlow = ''
for x in password:
    if x.islower():
        passwordlow += x

passwordspec = list('!@#$%^&*')

mailrules = [(email.count('@') == 1), \
                (email.find('@') < email.find('.')), \
                    ((email[0] not in ('@', '.')) and (email[-1] not in ('@', '.'))), \
                        (6 <= len(email) <= 30)]
passwordrules = [(len(password) >= 8), len(passwordnum) > 0, len(passwordup) > 0, \
                 len(passwordlow) > 0, any(sim in passwordspec for sim in password)]

print (f'Email: {email} →')

if mailrules[0] is False:
    print ('x @ менее или более одного раза')
if mailrules[1] is False:
    print ('x Содержит @ после .')
if mailrules[2] is False:
    print ('x Начинается или заканчивается на @ или .')
if mailrules[3] is False:
    print ('x Длина должна быть от 6 до 30 символов')
if all(mailrules):
    print ('OK')

print (f'Пароль: {password} →')

if passwordrules[0] is False:
    print ('x Длина должна быть больше 8')
if passwordrules[1] is False:
    print ('x Должна быть хотя одна цифра')
if passwordrules[2] is False:
    print ('x Должна быть хотя одна заглавная латинская')
if passwordrules[3] is False:
    print ('x Должна быть хотя одна строчная латинская')
if passwordrules[4] is False:
    print ('x Должен быть хотя один спецсимвол из !@#$%^&*')
if all(passwordrules):
    print ('OK')

8.
print ('Введите трёхстишие')
line1 = input().lower()
line2 = input().lower()
line3 = input().lower()
gl = list('аеёиоуыэюя')
slog13, slog2 = 0, 0
for x13 in line1 + line3:
    if x13 in gl:
        slog13 += 1
for x2 in line2:
    if x2 in gl:
        slog2 += 1
if (slog13 == 10) and (slog2 == 7):
    print ('Хайку')
else:
    print ('Не хайку')

9.
s = list(input('Введите зашифрованное слово, заканчивающееся на #: '))
if s[-1] in '#':
    s.pop(-1)
    result = ''
    while len(s) > 0:
        result += s.pop(0)
        if len(s) > 0:
            result += s.pop(-1)
    print (result)
else:
    print ('Ошибка! Отсутствует символ #')

10.
s = input('Введите имя в camelCase: ')
result = ''
for x in s:
    if x.isupper():
        result += '_' + x.lower()
    else:
        result += x
print ('Имя в snake_case: ', result)