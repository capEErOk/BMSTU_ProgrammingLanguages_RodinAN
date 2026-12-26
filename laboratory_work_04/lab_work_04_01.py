from random import randint, uniform


def make_array(n):
    array = []
    for _ in range(n):
        if randint(1, 6) == 1:
            array.append(0.0)
        else:
            array.append(round(uniform(-5, 5), 2))
    return array


def count_positive(array):
    count = 0
    for value in array:
        if value > 0:
            count += 1
    return count


def sum_after_last_zero(array):
    last = -1
    for i in range(len(array)):
        if array[i] == 0:
            last = i
    total = None
    if last != -1:
        total = 0.0
        for i in range(last + 1, len(array)):
            total += array[i]
    return total


def transform(array):
    first = []
    rest = []
    for value in array:
        if int(value) <= 1:
            first.append(value)
        else:
            rest.append(value)
    return first + rest


def print_array(array):
    for value in array:
        print(f"{value:.2f}", end="  ")
    print()


n = int(input("Количество элементов (1-30): "))
if not 1 <= n <= 30:
    print("Ошибка: n должно быть от 1 до 30")
else:
    mode = input("1 - случайный массив, 2 - ввод с клавиатуры: ")
    if mode == "2":
        data = []
        for i in range(n):
            data.append(float(input(f"a[{i + 1}] = ")))
    else:
        data = make_array(n)
    print("Исходный массив:")
    print_array(data)
    print("Количество положительных элементов:", count_positive(data))
    result = sum_after_last_zero(data)
    if result is None:
        print("Нулевых элементов нет")
    else:
        print(f"Сумма после последнего нуля: {result:.2f}")
    print("Преобразованный массив:")
    print_array(transform(data))
