from random import uniform


def make_matrix(n, low, high):
    matrix = []
    for _ in range(n):
        row = []
        for _ in range(n):
            row.append(round(uniform(low, high), 2))
        matrix.append(row)
    return matrix


def print_matrix(matrix):
    for row in matrix:
        for value in row:
            print(f"{value:8.2f}", end="")
        print()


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


n = int(input("Порядок матрицы n: "))
low = float(input("Минимальное значение элементов: "))
high = float(input("Максимальное значение элементов: "))

if n < 1 or low > high:
    print("Ошибка: нужно n >= 1 и минимум не больше максимума")
else:
    source = make_matrix(n, low, high)
    print("\nИсходная матрица:")
    print_matrix(source)
    arranged = arrange_diagonal(source)
    print("\nПреобразованная матрица:")
    print_matrix(arranged)
    number = first_row_without_positive(arranged)
    if number is None:
        print("\nСтрок без положительных элементов нет")
    else:
        print("\nПервая строка без положительных элементов:", number)
