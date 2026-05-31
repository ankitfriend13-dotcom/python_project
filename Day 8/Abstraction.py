# OOPS--Object oriented programming-- uses objects and classes
# whereas the procedural programming is about wiriting procedures or methods that performs operation on data
#advantage --
#       OOP is faster and easier to execute
#       OOP provides a clear structure for the programs
#       OOP makes it possible to create full reusable applications with less code and shorter development time

# a class is a template for objects, and an object is an instance of a class.
# When the individual objects are created, they inherit all the variables and methods from the class.




# Data Abstraction-- It is the property in which only the essential details are displayed to the user
# Non essential things are not displayed, ex- A car is viewed as the car, its components are hidden

# Abstract class-- It is a class which contains one or more abstract method
# Abstract method-- it is a method which is declared but contains no implementations

# In python, there is one 'ABC' pre defiend abstract method

# Example 1:

from abc import ABC,abstractmethod          #importing files

print("-------Data abstraction----------")
class A(ABC):
    @abstractmethod
    def display(self):
        None

class B(A):
    def display(self):
        print("Abstract method implemented")
obj=B()
obj.display()

# Example 2:
print("\n---------Implementing one more ------")
class cal(ABC):
    @abstractmethod
    def fun(self,a,b):
        pass

class add(cal):
    def fun(self,a,b):
        print(a+b)
class sub(cal):
    def fun(self,a,b):
        print(a-b)

aobj=add()
aobj.fun(10,20)
sobj=sub()
sobj.fun(200,100)

# Example 3: ----------Abstract method using hierarchy---
print("----------Abstract method using hierarchy---")
class Z(ABC):
    @abstractmethod
    def m1(self):
        pass

    @abstractmethod
    def m2(self):
        pass

class X(Z):
    def m1(self):
        print("X class")
class Y(X):
    def m2(self):
        print("Y class")

#xobj=X()            # Invalid--cannot do it coz in class X, only m1 is implemented

yobj=Y()            # Valid-- On creating obj for Y(), it will go Y class and then m2() and m1() methods
#xobj.m1()
yobj.m2()
yobj.m1()

# Important thing when creating obejct we should make sure that all the abstract class is already implemented otherwise it will give error
