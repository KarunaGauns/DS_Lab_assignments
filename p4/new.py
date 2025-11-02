file=open("./data.txt")
fileText=file.read()
lines=fileText.split('\n')
totalSalaryMale=0
totoalSalaryFemale=0

totalSalaryPerState={
    "goa":0,
    "kerla":0,
    "punjab":0
}

for line in range(1,len(lines)-1):
    row=lines[line]
    fields=row.split(",")
    salary=int(fields[1])
    gender=fields[3]
    state=fields[2]
    if fields[3]=="male":
        totalSalaryMale=totalSalaryMale+salary
    elif fields[3]=="female":
        totoalSalaryFemale=totoalSalaryFemale+salary

    totalSalaryPerState[state]=totalSalaryPerState[state]+salary
print(totalSalaryMale)
print(totoalSalaryFemale)
print(totalSalaryPerState)

