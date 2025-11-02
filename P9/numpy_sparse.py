#use numpy to check for sparse
import numpy as np
a = [[1, 0, 0, 1, 0],
     [0, 1, 0, 0, 0],
     [0, 0, 0, 0, 0],
     [1, 0, 1, 0, 0],
     [1, 1, 0, 1, 0]]

# Convert to NumPy array
arr = np.array(a)

# Check if matrix is rectangular (optional if you trust input)
def check_matrix(matrix):
    return matrix.ndim == 2 and all(len(row) == matrix.shape[1] for row in matrix)

# Check for sparsity
def check_sparse_numpy(matrix):
    total_elements = matrix.size
    zero_elements = np.count_nonzero(matrix == 0)
    return zero_elements > total_elements / 2

# Apply checks
if check_matrix(arr):
    print("matrix:\n", arr)
    print("Is sparse:", check_sparse_numpy(arr))