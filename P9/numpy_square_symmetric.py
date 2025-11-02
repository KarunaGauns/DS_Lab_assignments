# to check if square and symmetric using numpy
import numpy as np

a = [
    [1, 0, 0, 1, 1],
    [0, 1, 0, 0, 1],
    [0, 0, 0, 1, 0],
    [1, 0, 1, 0, 1],
    [1, 1, 0, 1, 0]
]
arr = np.array(a)
def check_matrix_np(matrix):
    return matrix.ndim == 2
def is_square_matrix_np(matrix):
    return matrix.shape[0] == matrix.shape[1]
def is_symmetric_matrix_np(matrix):
    if not is_square_matrix_np(matrix):
        return False
    return np.array_equal(matrix, matrix.T)
if check_matrix_np(arr):
    print("Matrix is valid.")
    print("Matrix:\n", arr)

    if is_square_matrix_np(arr):
        print("This is a square matrix.")
    else:
        print("This is NOT a square matrix.")

    if is_symmetric_matrix_np(arr):
        print("This is a symmetric matrix.")
    else:
        print("This is NOT a symmetric matrix.")
else:
    print("Invalid matrix.")