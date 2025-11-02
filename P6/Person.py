class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
p1=Person("John",36)
print(p1.name)
print(p1.age)


class Student:
    def __init__(self):
        self.marks=0

st1=Student()
st1.marks=79
st2=Student()
st2.marks=69
st3=Student()
st3.marks=84
st4=Student()
st4.marks=87

print(st1.marks)

students=[st1,st2,st3,st4]
def avgMarks(studentList):
    sumMarks=0
    for eachStudent in studentList:
        sumMarks=sumMarks+eachStudent.marks
    return sumMarks/len(studentList)
print(avgMarks(students))

