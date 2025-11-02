#!/usr/bin/python3
#check for sparse matrix
a=[[1,0,0,1,0],[0,1,0,0,0],[0,0,0,0,0],[1,0,1,0,0],[1,1,0,1,0]]

def check_matrix(matrix):
    if isinstance(matrix, list):
        row_length = len(matrix[0]) if matrix else 0
        for row in matrix:
            if not isinstance(row, list) or len(row) != row_length:
                return False
        return True
    return False
if (check_matrix(a)):
	def check_sparse(matrix):
		count=0
		zero=0
		for row in matrix:
			for value in row:
				count=count+1
				if value==0:
					zero+=1
		return zero>count/2
print("matrix",a)
print(check_sparse(a))	