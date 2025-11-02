# to check if matrix is horizontally symmetric using numpy
import numpy as np

b = [
    [1, 1, 1, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1]
]
arr = np.array(b)
def check_matrix_np(matrix):
    return matrix.ndim == 2
def is_horiz_symmetric_np(matrix):
    return np.array_equal(matrix, np.flipud(matrix))
if check_matrix_np(arr):
    if is_horiz_symmetric_np(arr):
        print("This is a horizontally symmetric matrix.")
    else:
        print("This is NOT a horizontally symmetric matrix.")
else:
    print("Invalid matrix.")