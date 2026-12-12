1.
print("Н -", ord("Н"), "Э -", ord("Э"), "О -", ord("О"))

2.
w = "Информатика"
print("CP1251:", w.encode("cp1251"))
print("UTF-8: ", w.encode("utf-8"))

Длина последовательности байтов слова «Информатика» в кодировке
UTF-8 составляет 22 байта, а в CP1251 - 11 байт, так как в UTF-8
каждый символ кириллицы кодируется 2 байтами, а в CP1251 - 1 байтом.

3.
w = input("Введите строку: ")
print ("Символов в строке: ", len(w))
print("Байтов в CP1251: ", len(w.encode("cp1251")))
print("Байтов в UTF-8: ", len(w.encode("utf-8")))

4.
print (b'\xd0\x9a\xd0\xbe\xd0\xb4\xd0\xb8\xd1\x80\xd0\xbe\xd0\xb2\xd0\xba\xd0\xb8'.decode('utf-8'))
print (b'\xd1\x88\xd0\xbf\xd0\xb0\xd1\x80\xd0\xb3\xd0\xb0\xd0\xbb\xd0\xba\xd0\xb0'.decode('utf-8'))
print (b'\xca\xee\xe4\xe8\xf0\xee\xe2\xea\xe8'.decode('cp1251'))

5.
a, b, c, d, e = "に", "好", "🌟", "μ", "ا"
print (a, b, c, d, e)
print (ord(a), ord(b), ord(c), ord(d), ord(e))
print (len(a.encode('utf-8')), len(b.encode('utf-8')), len(c.encode('utf-8')), \
       len(d.encode('utf-8')), len(e.encode('utf-8')))

6.
text = "Сообщение"
print ("Изначальное сообщение: ", text)
text_utf8 = text.encode('utf-8')
broken_text = text_utf8.decode('cp1251')
print ("Кракозябры: ", broken_text)
text_1251 = broken_text.encode('cp1251')
fixed_text = text_1251.decode('utf-8')
print ("Конечное сообщение: ", fixed_text)

7.
size_gb = float(input())
speed_mbit = float(input())
install_min = float(input())
size_mbit = size_gb * 1024 * 8
download_sec = int(size_mbit / speed_mbit)
down_mm = download_sec // 60
down_ss = download_sec % 60
all_sec = download_sec + int(install_min * 60)
all_mm = all_sec // 60
all_ss = all_sec % 60
print(f"Время скачивания: {down_mm:02d}:{down_ss:02d}")
print(f"Общее время: {all_mm:02d}:{all_ss:02d}")

8.
con = int(input())
vmest = int(input())
full_con = con // vmest
left_con = con % vmest
effect = (1 - (left_con / con)) * 100
print(f"Полных контейнеров: {full_con}")
print(f"Оставшийся товар: {left_con}")
print(f"Эффективность упаковки: {effect:.2f}%")