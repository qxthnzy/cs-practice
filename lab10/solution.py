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