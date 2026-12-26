r = float(input("Введите радиус R: "))

if r <= 0:
    print("Ошибка: R должен быть больше 0")
else:
    x = float(input("Введите x: "))
    y = float(input("Введите y: "))
    left = -r <= x <= 0 and y >= 0 and (x + r) ** 2 + y ** 2 <= r ** 2
    right = 0 <= x <= r and y <= 0 and (x - r) ** 2 + y ** 2 <= r ** 2
    if left or right:
        print("Попадает")
    else:
        print("Не попадает")
