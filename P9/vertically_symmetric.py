# to check if matrix is vertically symmetric
b = [
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 1]
]

def check_matrix(matrix):
    if isinstance(matrix, list):
        row_length = len(matrix[0]) if matrix else 0
        for row in matrix:
            if not isinstance(row, list) or len(row) != row_length:
                return False
        return True
    return False
def is_vert_matrix(matrix):
    size = len(matrix)
    for j in range(size // 2):
        if matrix[j] != matrix[size - 1 - j]:
            return False
    return True
if check_matrix(b):
    if is_vert_matrix(b):
        print("This is a vertically symmetric matrix.")
    else:
        print("This is NOT a vertically symmetric matrix.")
else:
    print("Invalid matrix.")