##### multiplication of matrix

a=[[1,2],[2,1],[4,5]]
b=[[1,1,2],[2,3,1]]


if(len(a[0])!=len(b)):
	print("cannot multiply")
else:
	c=[]
	for i in range(len(a)):
		row=[]
		for j in range(len(b[0])):
			total=0
			for k in range(len(b)):
				total += a[i][k]*b[k][j]
			row.append(total)
		c.append(row)
	print("product of matrices:",c)