# to plot a table of row,column and value
matrix = [
    [1, 0, 0, 1, 0],
    [0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [1, 0, 1, 0, 0],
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

def check_sparse(matrix):
    count = 0
    zero = 0
    for row in matrix:
        for value in row:
            count += 1
            if value == 0:
                zero += 1
    return zero > count / 2

def analyze_matrix(matrix):
    ones_count = 0
    nonzero_elements = []
    
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value != 0:
                nonzero_elements.append([i, j, value])
            if value == 1:
                ones_count += 1

    return ones_count, nonzero_elements

if check_matrix(matrix):
    print("Matrix:", matrix)
    print("Is sparse?", check_sparse(matrix))
    
    ones, nonzero_list = analyze_matrix(matrix)
    print("Number of ones:", ones)
    
    print("Row\tColumn\tValue")
    for elem in nonzero_list:
        print(f"{elem[0]}\t{elem[1]}\t{elem[2]}")
else:
    print("Invalid matrix")