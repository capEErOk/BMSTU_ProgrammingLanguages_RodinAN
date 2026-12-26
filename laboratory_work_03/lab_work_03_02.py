from random import uniform

r = float(input("Введите радиус R: "))

if r <= 0:
    print("Ошибка: R должен быть больше 0")
else:
    print(f"{'№':>3} {'X':>8} {'Y':>8}  Результат")
    for i in range(1, 11):
        x = uniform(-r, r)
        y = uniform(-r, r)
        left = -r <= x <= 0 and y >= 0 and (x + r) ** 2 + y ** 2 <= r ** 2
        right = 0 <= x <= r and y <= 0 and (x - r) ** 2 + y ** 2 <= r ** 2
        result = "Попадает" if left or right else "Не попадает"
        print(f"{i:>3} {x:>8.2f} {y:>8.2f}  {result}")
