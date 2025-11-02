file=open("./values.txt")
firstRow=0
totalSalary=0

for line in file:
    if firstRow==True:
        firstRow=False
    else:
        fields=line.split(",")
        salary=int(fields[1].strip())
        totalSalary=totalSalary+salary
print(totalSalary)