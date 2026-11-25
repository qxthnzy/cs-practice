import numpy as np


# Создание матрицы заданной формы
def make_table(
    rows: int, columns: int
) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()


# Получение прямоугольного фрагмента матрицы
def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int
) -> list[list[float]]:
    arr = np.asarray(matrix)

    return arr[row_start:row_stop, column_start:column_stop].tolist()


# Замена прямоугольного фрагмента в копии матрицы
def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float
) -> list[list[float]]:
    arr = np.asarray(matrix).copy()

    arr[row_start:row_stop, column_start:column_stop] = value

    return arr.tolist()

# Умножение матрицы на вектор
def matrix_vector_product(
    matrix: list[list[float]],
    vector: list[float]
) -> list[float]:
    arr = np.asarray(matrix)
    vec = np.asarray(vector)

    return (arr @ vec).tolist()


# Матричное умножение
def matrix_multiply(
    left: list[list[float]],
    right: list[list[float]]
) -> list[list[float]]:
    a = np.asarray(left)
    b = np.asarray(right)

    return (a @ b).tolist()


# Транспонирование матрицы
def transpose_matrix(
    matrix: list[list[float]]
) -> list[list[float]]:
    arr = np.asarray(matrix)

    return arr.T.tolist()

# Решение системы линейных уравнений
def solve_system(
    matrix: list[list[float]],
    vector: list[float]
) -> list[float]:
    a = np.asarray(matrix, dtype=float)
    b = np.asarray(vector, dtype=float)

    result = np.linalg.solve(a, b)

    return np.round(result, 6).tolist()


# Среднее значение по последней оси тензора
def tensor_channel_mean(tensor: list) -> list:
    arr = np.asarray(tensor, dtype=float)

    return arr.mean(axis=-1).tolist()


# Евклидово расстояние между точками
def point_distance(
    first: list[float],
    second: list[float]
) -> float:
    a = np.asarray(first, dtype=float)
    b = np.asarray(second, dtype=float)

    return round(float(np.linalg.norm(a - b)), 6)