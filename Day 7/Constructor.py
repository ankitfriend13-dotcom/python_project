# Constructor
#   Constructors are generally used for instantiating an object. initializing objects when they are created.
#   The task of constructors is to initialize(assign values) to the data members of the class when an object of the class is created.
"""
Method VS Constructor
Method:    can give any name
            returns the value
            method can take arguments/parameters
            we have to use an object to invoke the method
Constructor:      name is fixed     __init__(self):
                  It will not return any value
                  It can also take arg/parameters
                  It is already invoked during object creation
"""
# Example 1:    -----------Creating Constructor
class MyClass1:
    def __init__(self):
        print("This is a contructor")
    def m1(self):
        print("Hello")

mc=MyClass1()           #this invoke constructor automatically
mc.m1()                 #method we have to call explicity by using object

# Example 2:    -------Passing argument through constructor--
# parameterised contructor
class MyClass2:
    name="John"
    def __init__(self,name):       #Constructor with argument
        print(name)
        print(self.name)

mc=MyClass2("David")        # calling paramerterised constructor

# Exmaple 3
# requirement: Emp class
        # constructor: eid, ename, sal
        # display(): print eid, ename & sal

class Emp:

    def __init__(self,eid,ename,sal):
        self.eid=eid                # creating class variable inside the constructor
        self.ename=ename
        self.sal=sal
    def display(self):
        print(self.eid,self.ename,self.sal)

e1=Emp(101,"John",50000)
e1.display()

# Example 4:    --- string constructor

class stud:
    def __init__(self,sid,sname,percent):
        self.sid=sid
        self.sname=sname
        self.percent=percent
    def __str__(self):
        return(self.sname)          #only returns string variable

s1=stud(12,"John",80)
print(s1)

