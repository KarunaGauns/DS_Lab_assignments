####subtraction of matrix
a=[[4,5,1],[3,6,7],[9,8,6]]
b=[[1,2,1],[2,5,3],[6,5,2]]

def check_matrix(matrix):
    if isinstance(matrix, list):
        row_length = len(matrix[0]) if matrix else 0
        for row in matrix:
            if not isinstance(row, list) or len(row) != row_length:
                return False
        return True
    return False
if check_matrix(a) and check_matrix(b):
    if len(a) == len(b) and len(a[0]) == len(b[0]):
        c = []
        for i in range(len(a)):
            row = []
            for j in range(len(a[i])):
                row.append(a[i][j] - b[i][j])
            c.append(row)

        print("Matrix c (a - b):")
        for row in c:
            print(row)
    else:
        print("Matrices have different dimensions, can't add them.")
else:
    print("One or both matrices are not valid.")
