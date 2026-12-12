import random

def B1():
    def func(x):
        return x ** 2 / 10 + 1

    a, b = -2, 5
    Nl = [10, 100, 1000, 10000]

    for N in Nl:
        h = (b - a) / N

        values = []
        for i in range(N):
            x_i = a + i * h
            values.append(func(x_i))

        S = 0
        for v in values:
            S += v * h

        print(f"N = {N}, S = {S:.4f}") # сделала побольше чтобы видна разница была

def B2():
    def func(x):
        return x ** 2 / 10 + 1

    a, b = -2, 5
    Nl = [10, 100, 1000, 10000]

    for N in Nl:
        h = (b - a) / N

        values = []
        for i in range(1, N):
            x_i = a + i * h
            values.append(func(x_i))

        S = (h / 2) * (func(a) + func(b))
        for v in values:
            S += v * h

        print(f"N = {N}, S = {S:.4f}")

def B3():
    n = int(input('Введите значение n: '))
    if n % 2 == 0 or n < 1:
        print("n должно быть нечётным положительным числом")
        return 1

    matrix = [[0] * n for _ in range(n)]
    r = 0  # строка
    c = n // 2  # колонка

    for i in range(1, n * n + 1):
        matrix[r][c] = i
        next_r = (r - 1) % n
        next_c = (c + 1) % n
        if matrix[next_r][next_c] == 0:
            r = next_r
            c = next_c
        else:
            r = (r + 1) % n

    half = n // 2
    pairs = list(range(half))

    random.shuffle(pairs)
    row_order = [pairs[i] if i < half else (half if i == half else n - 1 - pairs[n - 1 - i]) for i in range(n)]
    matrix = [matrix[i] for i in row_order]

    random.shuffle(pairs)
    col_order = [pairs[i] if i < half else (half if i == half else n - 1 - pairs[n - 1 - i]) for i in range(n)]
    matrix = [[row[j] for j in col_order] for row in matrix]

    if random.randint(0, 1) == 1:
        for i in range(n):
            matrix[i] = matrix[i][::-1]

    if random.randint(0, 1) == 1:
        for a in range(n):
            for b in range(n):
                matrix[a][b] = (n * n + 1) - matrix[a][b]

    for row in matrix:
        print(*row)

    magic_const = n * (n**2 + 1) // 2
    print(f"Магическая константа = {magic_const}.")

    for b in range(n):
        if sum(matrix[b]) != magic_const:
            print("Проверка провалена в строках")
            return 1
        suma = 0
        for a in range(n):
            suma += matrix[a][b]
        if suma != magic_const:
            print("Проверка провалена в столбцах")
            return 1

    glava = 0
    pobochka = 0
    for i in range(n):
        glava += matrix[i][i]
        pobochka += matrix[i][n - 1 - i]

    if glava != magic_const or pobochka != magic_const:
        print("Проверка провалена: ошибка в диагоналях")
        return 1

    print("Проверка успешно пройдена!")
    return 0

def B4():
    n = int(input('Кол-во сокровищ: '))
    coord = []
    for _ in range(n):
        coord.append(list(map(int, input('Координаты: ').split())))
    alex = list(map(int, input('Координаты Александра: ').split()))
    best = 1000
    best_coords = []
    for i in coord:
        distance = ((i[0] - alex[0]) ** 2 + (i[1] - alex[1]) ** 2) ** 0.5
        if best > distance:
            best = round(distance, 2)
            best_coords = i
    print('Ближайшее сокровище:', *best_coords)
    print(f'Расстояние: {best}')

def B5():
    nums = [12, -5, 0, 7, 18, -3, 9, 24, 6, 15]
    chet = list(filter(lambda x: x % 2 == 0, nums))
    polog = list(filter(lambda x: x > 0, nums))
    special = list(filter(lambda x: x % 2 == 0 and x > 5, nums))

    print(f"Чётные: {chet}")
    print(f"Положительные: {polog}")
    print(f"Кратные 3 и >5: {special}")

def B6():
    words = ["яблоко", "кот", "программирование", "дом", "молоко"]
    students = [("Аня", 20), ("Борис", 18), ("Вера", 22), ("Глеб", 19)]
    nums = [33, 12, 45, 21, 8, 99]
    dlina = sorted(words, key=lambda x: len(x))
    vozrast = sorted(students, key=lambda x: x[1], reverse=True)
    chisla = sorted(nums, key=lambda x: x % 10)

    print(dlina)
    print(vozrast)
    print(chisla)

def B7():
    students = [
        ("Аня", 5), ("Борис", 3), ("Вера", 4),
        ("Глеб", 5), ("Дина", 2), ("Егор", 4),
        ("Жанна", 5), ("Зоя", 3)
    ]
    students = sorted(
        sorted(filter(lambda x: x[1] > 3, students), key=lambda x: x[0]),
        key=lambda x: x[1],
        reverse=True,
    )
    for name, grade in students:
        print(f"{name} — {grade}")

    sr_b = sum(grade for _, grade in students) / len(students)
    print(f"Средний балл: {sr_b}")

def B8orig():
    n, m = map(int, input().split())
    rassadka = [list(map(int, input().split())) for _ in range(n)]
    k = int(input())
    for x in range(n):
        ryad = 0
        for i in rassadka[x]:
            if i == 0:
                ryad += 1
                if ryad >= k:
                    print(x + 1)
                    return 0
            else:
                ryad = 0
    print(0)
    return 0

def B8():
    k = int(input())
    for x in range(len(rassadka)):
        ryad = 0
        for i in rassadka[x]:
            if i == 0:
                ryad += 1
                if ryad >= k:
                    print(x + 1)
                    return 0
            else:
                ryad = 0
    print(0)
    return 0

rassadka = [
[0, 1, 0, 0, 0],
[1, 0, 0, 0, 0],
[0, 0, 0, 0, 1],
[1, 1, 1, 0, 0],
[0, 0, 0, 0, 0]
]

def B9():
    n, m = map(int, input().split())
    A = [[0] * m for _ in range(n)]
    for r in range(n):
        for c in range(m):
            if r == 0 or c == 0:
                A[r][c] = 1
            else:
                A[r][c] = A[r - 1][c] + A[r][c - 1]
    for r in A:
        for x in r:
            print(f"{x:6}", end=" ")
        print()

def tokenize(text):
    razdel = [
        " ", "\t", "\n", ",", ";", ":",
        "!", "?", "(", ")", "[", "]", "{", "}",
        '"', "«", "»", "…", "—", "–"
        ]
    cifry = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

    tokens = []
    slovo = ""

    for i in range(len(text)):
        char = text[i]
        if char == "." or char == "-" or char == "'":
            if i > 0 and i < len(text) - 1:
                sleva = text[i - 1]
                sprava = text[i + 1]

                if char == ".":
                    if sleva in cifry and sprava in cifry:
                        slovo += char
                    else:
                        if slovo != "":
                            tokens.append(slovo)
                            slovo = ""
                else:
                    if sleva not in razdel and sprava not in razdel:
                        slovo += char
                    else:
                        if slovo != "":
                            tokens.append(slovo)
                            slovo = ""
            else:
                if slovo != "":
                    tokens.append(slovo)
                    slovo = ""

        elif char in razdel:
            if slovo != "":
                tokens.append(slovo)
                slovo = ""

        else:
            slovo += char

    if slovo != "":
        tokens.append(slovo)

    return tokens

def B11():
    massa = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
    n = int(input('window_size: '))
    winda = []
    for i in range(len(massa) - n + 1):
        kopilka = []
        for b in range(n):
            kopilka.append(massa[i + b])
        winda.append(kopilka)
    print(winda)

def markdown_to_html(md):
    if md == "":
        return ""

    lines = md.split("\n")
    html_lines = []

    for i in range(len(lines)):
        line = lines[i]

        if line == "":
            html_lines.append("")
            continue

        level = 0
        if line[0] == "#":
            for char in line:
                if char == "#":
                    level += 1
                else:
                    break

        is_header = False
        if 1 <= level <= 6 and len(line) > level and line[level] == " ":
            is_header = True

        while "**" in line:
            pos1 = line.find("**")
            if pos1 != -1:
                line = line[:pos1] + "<b>" + line[pos1 + 2 :]

            pos2 = line.find("**")
            if pos2 != -1:
                line = line[:pos2] + "</b>" + line[pos2 + 2 :]

        while "`" in line:
            pos1 = line.find("`")
            if pos1 != -1:
                line = line[:pos1] + "<code>" + line[pos1 + 1 :]
            pos2 = line.find("`")
            if pos2 != -1:
                line = line[:pos2] + "</code>" + line[pos2 + 1 :]

        if is_header == 1:
            text = line[level + 1 :]
            html_lines.append(f"<h{level}>{text}</h{level}>")
        else:
            html_lines.append(f"<p>{line}</p>")

    result = ""
    for i in range(len(html_lines)):
        result += html_lines[i]
        if i < len(html_lines) - 1:
            result += "\n"

    print(result)


# Это для 12го:
# markdown_to_html("# Привет")
# markdown_to_html("### Тема")
# markdown_to_html("###### Мелкий")
# markdown_to_html("Это **важно**")
# markdown_to_html("Код `x`")
# markdown_to_html("")

# Это для 10го:
# print(tokenize("Привет, мир! Как дела?"))

B1()