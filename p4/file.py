file=open("./data.txt")
fileText=file.read()
lines=fileText.split('\n')
totalSalaryMale=0
totoalSalaryFemale=0

for line in range(1,len(lines)-1):
    row=lines[line]
    fields=row.split(",")
    salary=int(fields[1])
    if fields[3]=="male":
        totalSalaryMale=totalSalaryMale+salary
    elif fields[3]=="female":
        totoalSalaryFemale=totoalSalaryFemale+salary
print(totalSalaryMale)
print(totoalSalaryFemale)
