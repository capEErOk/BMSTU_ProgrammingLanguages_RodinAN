from pathlib import Path

INPUT_FILE = Path("lab_06_04_in.txt")
OUTPUT_FILE = Path("lab_06_04_out.txt")


def read_array(path):
    with open(path, encoding="utf-8") as file:
        return [float(item) for item in file.read().split()]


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


def format_array(array):
    return "  ".join(f"{value:.2f}" for value in array)


if not INPUT_FILE.exists():
    INPUT_FILE.write_text("3.5 -1.2 0 4.1 1.7 0 2.5 -0.4 1.9\n",
                          encoding="utf-8")

data = read_array(INPUT_FILE)
total = sum_after_last_zero(data)
with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    file.write(f"Исходный массив: {format_array(data)}\n")
    file.write(f"Положительных элементов: {count_positive(data)}\n")
    if total is None:
        file.write("Нулевых элементов нет\n")
    else:
        file.write(f"Сумма после последнего нуля: {total:.2f}\n")
    file.write(f"Преобразованный массив: {format_array(transform(data))}\n")

print(OUTPUT_FILE.read_text(encoding="utf-8"))
