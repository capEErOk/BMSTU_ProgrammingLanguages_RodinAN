from math import sqrt

x = float(input("Введите x из [-5; 5]: "))

if x < -5 or x > 5:
    print("Функция на этом значении не определена")
else:
    if x < -3:
        y = 1
    elif x <= -1:
        y = 0 - sqrt(4 - (x + 1) ** 2)
    elif x <= 2:
        y = -2
    else:
        y = x - 4
    print(f"X = {x:.2f}  Y = {y:.2f}")
