from math import sqrt


def z1(m):
    return sqrt((3 * m + 2) ** 2 - 24 * m) / (3 * sqrt(m) - 2 / sqrt(m))


def z2(m):
    return sqrt(m)


m = float(input("Введите m (m > 0, m != 2/3): "))
if m <= 0 or abs(3 * m - 2) < 1e-9:
    print("Ошибка: требуется m > 0 и m != 2/3")
else:
    print(f"z1 = {z1(m):.6f}")
    print(f"z2 = {z2(m):.6f}")
