# PackStud---->Stud--->Student----->dispstu()
# PackEmp----->Emp---->Employee---->dispemp()
# PackClient----->Client which will call above methods

import sys

sys.path.append("C:/Users/Ankit/PycharmProjects/pythonProject/Day 9/PakageExamples/PackStud")

sys.path.append("C:/Users/Ankit/PycharmProjects/pythonProject/Day 9/PakageExamples/PackEmp")

import Stud
import Emp

sobj=Stud.Student("John",21,78)
eobj=Emp.Employee("Scott",101,50000)

sobj.dispstu()
eobj.dispemp()

