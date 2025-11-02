file=open("./read_data.txt")
fileText=file.read()
print(fileText)
records=fileText.split('\n')
print(len(records))
file.close()
employeeList=[]

class Organisation:
    def __init__(self):
        self.stateList={}
    def checkIfKeyExists(self,empLocation):
        isFound=False
        for state in self.stateList.keys():
            if state==empLocation:
                return
        self.stateList[empLocation]=[]
    def loadList(self):
        for i in range(1,len(records)-1):
            recordDetails=records[i].split(',')
            empName=recordDetails[0]
            empLocation=recordDetails[1]
            empGender=recordDetails[2]
            empSalary=recordDetails[3]
           
            empObject=Employee(empName,empLocation,empGender,empSalary,)
            self.checkIfKeyExists(empLocation)
            self.stateList[empLocation].append(empObject)
class Employee:
    def __init__(self,name,location,gender,salary):
        self.emp_name=name
        self.emp_location=location
        self.emp_gender=gender
        self.emp_salary=salary
class state:
    def __init__(self,sname):
        self.state_name=sname
        self.employeeList=[]

    def totalSalaryToBePaid(self):
        totalSalary=0
        for emp in self.employeeList:
            totalSalary=totalSalary+int(emp.emp_salary)
        return totalSalary
org=Organisation()
org.loadList()
    
    
    
