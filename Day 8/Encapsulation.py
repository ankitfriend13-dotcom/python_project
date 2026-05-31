# Encapsulation
# In python we can restrict the access of methods and variables
# This prevents the data from being modified by accident and is know as encapsulation
# This is achieved by using private variables and methods
# __ 'two underscore' is used to make a var or method priavte, in java we have keyword private

"""
Types of access modifier
    1. public -- by default all the var and methods are public in python
                And can be accessed from anywhere
    2. Private -- We need to  define a var or method private by wiriting two undersocres '__'
                Accessible only in their own class
    3.  Protected   --  can be access from the derived class only, and can pe impleted by using single
                        underscore '_'
"""

# Example 1:        -----creating and accessing private variable-----
print("-----creating and accessing private variable-----")
class MyClass:
    __a=10      # private var
    def display(self):
        print(self.__a)     #cannot be accessed outside the class
obj=MyClass()
obj.display()
# print(MyClass.__a)    cannot access


# Example 2:  ----creating and accessing private method----
print("\n----creating and accessing private method----")

class MyClass1:
    def __display1(self):
        print("This private method....")
    def display2(self):
        print("This is not a private method")
        self.__display1()

# we cannot access private method "__display1()" outside the class
# So we need to create another method to access the priavte method

obj1=MyClass1()
obj1.display2()

# obj1.__display1()  not accessible as it is priavte


# Example 3: ----Alternate way to access private variable outside of the class indirectly using a method---
print("\n----Alternate way to access private variable outside of the class indirectly using a method---")
class MyClass2:
    __empid=101

    def getempid(self,eid):
        self.__empid=eid

    def displayid(self):
        print(self.__empid)
obj2=MyClass2()

obj2.displayid()    # calling method and printing private varibale
# changing the value of priavte variable
obj2.getempid(105)
obj2.displayid()


