#1
def A():
    import random
    a = set()
    while len(a) < 6:
        a.add(random.randint(1, 49))
    print (*a)

#2
def B():
    a, b = list(map(int, input().split())), []
    for i in range (len(a)):
        if a[i] > a[i-1]:
            b.append(a[i])
    print (*b)

#3
def C():
    x = int(input('Рост Андрея: '))
    heights = list(map(int, input('Росты учащихся в строю: ').split()))
    pos = len(heights) + 1
    for i in range (len(heights)):
        if heights[i] < x:
            pos = i + 1
            break
    print (pos)

#4
def D():
    import random
    a = []
    k = 0
    while True:
        a.append(random.choice(['O', 'P']))
        k += 1
        if len(a) >= 3 and a[-1] == a[-2] == a[-3]:
            break
    print (*a, f'(попыток: {k})')

#5
def E():
    depths = [1, 3, 2, 5, 4, 6, 1]
    treasure = []

    for i in range(1, len(depths) - 1):
        if depths[i] > depths[i - 1] and depths[i] > depths[i + 1]:
            treasure.append(i)

    treasure_res = [depths[ind] for ind in treasure]
    max_treasure_res = max(treasure_res)
    depths.remove(max_treasure_res)

    print(depths)

#6
def F():
    card = input("Введите номер карты: ")
    digits = [int(d) for d in card]
    even = []
    odd = []
    for i, digit in enumerate(digits, start=1):
        if i%2 == 0:
            even.append(digit)
        else:
            oddextra = digit*2
            if oddextra > 9:
                oddextra -= 9
            odd.append(oddextra)
    res = sum(even) + sum(odd)

    if res % 10 == 0:
        print("Корректный номер")
    else:
        print("Некорректный номер")

def G():
    n = int(input('Введите кол-во слов: '))
    print('Введите слова:')
    words = []
    while n != 0:
        words.append(input())
        n -= 1

    newwords = []
    for i, word in enumerate (words):
        if len(word)-2 >= 10:
            newwords.append(word[0] + str(len(word)-2) + word[-1])
        else:
            newwords.append(word)

    print (*newwords)

def H():
    n = int(input('Введите кол-во комнат: '))
    print('Занято и максимум (через пробел):')
    rooms = []
    while n != 0:
        rooms.append(list(map(int, input().split())))
        n -= 1
    k=0
    for i, room in enumerate (rooms):
        if room[0] < room[1]:
            k += 1
    print (k)

def I():
    n, k = int(input('Введите кол-во элементов: ')), int(input('Введите k позиций: '))
    a = list(map(int, input('Список: ').split()))

    res = a[-k:] + a[:-k]

    print ('Результат сдвига: ', *res)

def L():
    n = int(input('Кол-во человек: '))
    k = int(input('Выбывает каждый: '))
    p = [i for i in range(n, 0, -1)] [::-1]
    out = []
    ind = 0
    while len(p) > 1:
        ind = (ind + k - 1) % len(p)
        out.append(p.pop(ind))

    print ('Порядок выбывания участников: ', *out)
    print ('Номер оставшегося в ЖИВЫХ: ', *p)

def M():
    grades = [" 5 ", "неявка", "4", " хор ", "", "100", "2", "два"]
    cleaned = []
    for i in grades:
        nostrip = i.strip()
        match nostrip:
            case '5' | 'отл':
                cleaned.append(5)
            case '4' | 'хор':
                cleaned.append(4)
            case '3' | 'уд':
                cleaned.append(3)
            case '2' | 'неуд':
                cleaned.append(2)
    cleaned = list(set(cleaned)) [::-1]

    print (cleaned)

def Q():
    n = int(input('Кол-во команд: '))

    commands = input().split()
    x = 0
    y = 0

    for cmd in commands:
        match cmd:
            case 'U':
                y += 1
            case 'D':
                y -= 1
            case 'L':
                x -= 1
            case 'R':
                x += 1

    distance = abs(x) + abs(y)

    print('Координаты: ', x, y)
    print('Манхэттенское расстроение: ', distance)

if __name__ == '__main__':
    Q()