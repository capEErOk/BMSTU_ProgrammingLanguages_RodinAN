from math import sqrt


def func(x):
    if x < -5 or x > 5:
        y = None
    elif x < -3:
        y = 1
    elif x <= -1:
        y = 0 - sqrt(4 - (x + 1) ** 2)
    elif x <= 2:
        y = -2
    else:
        y = x - 4
    return y


x_beg = float(input("Xbeg = "))
x_end = float(input("Xend = "))
dx = float(input("dx = "))

if dx <= 0 or x_end < x_beg:
    print("Ошибка: нужно dx > 0 и Xend >= Xbeg")
else:
    line = "+----------+----------+"
    print("Таблица значений функции")
    print(line)
    print(f"|{'X':^10}|{'Y':^10}|")
    print(line)
    for i in range(int((x_end - x_beg) / dx + 1e-9) + 1):
        x = x_beg + i * dx
        y = func(x)
        text = "не опр." if y is None else f"{y:.2f}"
        print(f"|{x:^10.2f}|{text:^10}|")
    print(line)
