from pathlib import Path

INPUT_FILE = Path("lab_06_05_in.txt")
OUTPUT_FILE = Path("lab_06_05_out.txt")


def read_matrix(path):
    matrix = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.strip():
                matrix.append([float(item) for item in line.split()])
    return matrix


def write_matrix(file, matrix):
    for row in matrix:
        for value in row:
            file.write(f"{value:8.2f}")
        file.write("\n")


def arrange_diagonal(matrix):
    result = []
    for row in matrix:
        result.append(row[:])
    n = len(result)
    for k in range(n):
        max_i, max_j = k, k
        for i in range(n):
            for j in range(n):
                fixed = i == j and i < k
                if not fixed and result[i][j] > result[max_i][max_j]:
                    max_i, max_j = i, j
        result[k][k], result[max_i][max_j] = (
            result[max_i][max_j], result[k][k])
    return result


def first_row_without_positive(matrix):
    number = None
    for i in range(len(matrix) - 1, -1, -1):
        has_positive = False
        for value in matrix[i]:
            if value > 0:
                has_positive = True
        if not has_positive:
            number = i + 1
    return number


if not INPUT_FILE.exists():
    INPUT_FILE.write_text("-1 -2 -3\n4 -5 -6\n-7 -8 9\n", encoding="utf-8")

source = read_matrix(INPUT_FILE)
if not source or any(len(row) != len(source) for row in source):
    print("Ошибка: матрица в файле должна быть квадратной")
else:
    arranged = arrange_diagonal(source)
    number = first_row_without_positive(arranged)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write("Исходная матрица:\n")
        write_matrix(file, source)
        file.write("Преобразованная матрица:\n")
        write_matrix(file, arranged)
        if number is None:
            file.write("Строк без положительных элементов нет\n")
        else:
            file.write(f"Первая строка без положительных: {number}\n")
    print(OUTPUT_FILE.read_text(encoding="utf-8"))
