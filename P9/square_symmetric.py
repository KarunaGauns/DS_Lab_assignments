#check if matrix is square and symmetric
a = [
    [1, 0, 0, 1, 1],
    [0, 1, 0, 0, 1],
    [0, 0, 0, 1, 0],
    [1, 0, 1, 0, 1],
    [1, 1, 0, 1, 0]
]

def check_matrix(matrix):
    if isinstance(matrix, list):
        row_length = len(matrix[0]) if matrix else 0
        for row in matrix:
            if not isinstance(row, list) or len(row) != row_length:
                return False
        return True
    return False

def is_square_matrix(matrix):
    return len(matrix) == len(matrix[0])

def is_symmetric_matrix(matrix):
    if not is_square_matrix(matrix):
        return False
    size = len(matrix)
    for i in range(size):
        for j in range(size):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True

if check_matrix(a):
    print("Matrix is valid.")
    print("Matrix:")
    for row in a:
        print(row)
    
    if is_square_matrix(a):
        print("This is a square matrix.")
    else:
        print("This is NOT a square matrix.")
    
    if is_symmetric_matrix(a):
        print("This is a symmetric matrix.")
    else:
        print("This is NOT a symmetric matrix.")
else:
    print("Invalid matrix.")