# Creating inheritance
# a programming procedure that allows you to reuse code by referencing the behaviors and data of an object.
# In other words, a class that inherits from another class shares all the attributes and methods of the referenced clas

# Example 1:    ----Single Inheritance------
print("----Single Inheritance------")
class A:
    def m1(self):
        print("This is m1 method from Class A")
class B(A):
    def m2(self):
        print("This is m2 method from Class B")

obj=B()         # creating object of B
obj.m1()        # calling method of class A through class B object
obj.m2()        # Calling method of Class B by B object

# Example 2:
print("\n--------One more example so single inheritance-----")
class A1:
    x,y=10,20
    def m1(self):
        print(self.x+self.y)

class B1(A1):
    a,b=200,100
    def m2(self):
        print(self.a-self.b)
obj1=B1()
obj1.m1()
obj1.m2()

# Example 3:--------Accessing local, class and parent class variables-----
print("\n--------Accessing local, class and parent class variables-----")
class A2:
    a,b=10,20
class B2(A2):
    x,y=100,200
    def m(self,i,j):
        print("Local Var: ",i+j)                  #local variables
        print("Class var: ",self.x+self.y)        #class variables
        print("Parent class var: ",self.a+self.b)        #parent class variables
obj2=B2()
obj2.m(1,2)

#Example 4: ----------Accessing method of parent class from child------
print("\n----------Accessing method of parent class from child------")
class A3:
    def display(self):
        print("This is a parent class......")
class B3(A3):
    def display2(self):
        print("This is a child class....")
        super().display()               #calling method from parent class

obj3=B3()
obj3.display2()
