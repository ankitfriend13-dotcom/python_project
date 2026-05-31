# Polymorphism- can be implemented by methodoverloading
#method overloading
#--------------object can have many forms,
# Polymophism- refers to the ability of a class to take on multiple forms
# suppose there's one class
# class-
#    add(1,2)
#    add(1,2,3)
#    add(1,2,3,4)

# Polymorphism is not fully supported but we can achive it indireclty through method overloading
# Method Overloading is an example of Compile time polymorphism
# Method overriding is an example of run time polymorphism.

# In java method overloading is different and in pyhton is little different

""" In JAVA we write multiple functions with same name just with different data types or different number of data types
    In python we pass different data types or diff. number of data types"""


# Example1 :

class Human:
    def sayhello(self,name=None):
        if name is not None:
            print("Hello "+name)
        else:
            print("Hello")

obj1=Human()
obj1.sayhello()                     #method overloading
obj1.sayhello("John")


# Example 2:

class calculator:
    def add(self,a=0,b=0,c=0,d=0):
        print("Addition: ",a+b+c+d)

obj2=calculator()
obj2.add()
obj2.add(1,2)
obj2.add(1,2,3)
obj2.add(1,2,3,4)


