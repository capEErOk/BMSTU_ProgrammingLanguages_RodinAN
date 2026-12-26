from math import log


def ln_series(x, eps):
    q = (x - 1) / x
    term = q
    total = term
    count = 1
    while abs(term) >= eps:
        term *= q * count / (count + 1)
        total += term
        count += 1
    return total, count


x_beg = float(input("Xbeg (> 0.5) = "))
x_end = float(input("Xend = "))
dx = float(input("dx = "))
eps = float(input("eps = "))

if x_beg <= 0.5 or x_end < x_beg or dx <= 0 or eps <= 0:
    print("Ошибка: Xbeg > 0.5, Xend >= Xbeg, dx > 0, eps > 0")
else:
    line = "+----------+------------+------------+-------+"
    print("Вычисление ln(x) с помощью ряда")
    print(line)
    print(f"|{'X':^10}|{'ряд':^12}|{'math.log':^12}|{'N':^7}|")
    print(line)
    for i in range(int((x_end - x_beg) / dx + 1e-9) + 1):
        x = x_beg + i * dx
        y, n = ln_series(x, eps)
        print(f"|{x:^10.2f}|{y:^12.6f}|{log(x):^12.6f}|{n:^7}|")
    print(line)
