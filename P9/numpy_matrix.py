# to use numpy to do that
import numpy as np

a = [
    [1, 0, 0, 1, 0],
    [0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [1, 0, 1, 0, 0],
    [1, 1, 0, 1, 0]
]

# Convert list to NumPy array
arr = np.array(a)
def check_matrix_np(matrix):
    return matrix.ndim == 2

def check_sparse_np(matrix):
    zero_count = np.count_nonzero(matrix == 0)
    total = matrix.size
    return zero_count > total / 2

def analyze_matrix_np(matrix):
    ones_count = np.count_nonzero(matrix == 1)
    
    nonzero_indices = np.argwhere(matrix != 0)
    nonzero_values = matrix[matrix != 0]
    
    nonzero_elements = np.hstack((nonzero_indices, nonzero_values.reshape(-1, 1)))
    
    return ones_count, nonzero_elements

if check_matrix_np(arr):
    print("Matrix:\n", arr)
    print("Is sparse?", check_sparse_np(arr))
    
    ones, nonzero_list = analyze_matrix_np(arr)
    print("Number of ones:", ones)
    
    print("Row\tColumn\tValue")
    for row, col, val in nonzero_list:
        print(f"{row}\t{col}\t{val}")
else:
    print("Invalid matrix")