# to check if matrix is horizontally symmetric
b = [
    [1, 1, 1, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1]
]
def check_matrix(matrix):
    if isinstance(matrix, list):
        row_length = len(matrix[0]) if matrix else 0
        for row in matrix:
            if not isinstance(row, list) or len(row) != row_length:
                return False
        return True
    return False
def is_horiz_matrix(matrix):
    size = len(matrix)
    for i in range(size // 2):
        if matrix[i] != matrix[size - 1 - i]:
            return False
    return True
if check_matrix(b):
    if is_horiz_matrix(b):
        print("This is a horizontally symmetric matrix.")
    else:
        print("This is NOT a horizontally symmetric matrix.")
else:
    print("Invalid matrix.")