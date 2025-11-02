#to check if matrix is vertically symmmetric using numpy
import numpy as np
b = [
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 1]
]
arr = np.array(b)
def check_matrix_np(matrix):
    return matrix.ndim == 2
def is_vert_symmetric_np(matrix):
    return np.array_equal(matrix, np.fliplr(matrix))
if check_matrix_np(arr):
    if is_vert_symmetric_np(arr):
        print("This is a vertically symmetric matrix.")
    else:
        print("This is NOT a vertically symmetric matrix.")
else:
    print("Invalid matrix.")
