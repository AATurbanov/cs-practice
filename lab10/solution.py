import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    result = np.arange(columns * rows).reshape(rows, columns)

    return result.tolist()

def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int) -> list[list[float]]:
    matrix = np.array(matrix)
    result = matrix[row_start:row_stop, column_start:column_stop]

    return result.tolist()

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int, value: float) -> list[list[float]]:
    matrix = np.array(matrix)
    changed_matrix = matrix.copy()
    changed_matrix[row_start:row_stop, column_start:column_stop] = value

    return changed_matrix.tolist()

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    matrix = np.array(matrix)
    vector = np.array(vector)
    result = matrix@vector

    return result.tolist()

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    left = np.array(left)
    right = np.array(right)
    result = left@right

    return result.tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    matrix = np.array(matrix)
    result = matrix.T

    return result.tolist()

def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    matrix = np.array(matrix)
    vector = np.array(vector)
    x = np.linalg.solve(matrix, vector)

    return x.tolist()

def tensor_channel_mean(tensor: list) -> list:
    return np.mean(tensor, axis=-1).tolist()

def point_distance(first: list[float], second: list[float]) -> float:
    first = np.array(first)
    second = np.array(second)
    return np.linalg.norm(first - second)

