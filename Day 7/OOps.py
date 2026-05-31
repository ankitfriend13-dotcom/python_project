# Example:  -----   Object Creation -----
print("-----   Object Creation -----")

class MyClass:
    def myfun(self):
        pass   #pass keyword is used to execute nothing; it means, when we don't want to execute code, the pass can be used to execute empty
    def display(self):
        print("john")

MyClass()           #object creation
mc1=MyClass()       # we are storing the MyClass in mc1(object variable)
mc1.myfun()         # calling function
mc1.display()

# two types of methods can be created within the class
#   1. instance method: We can call only through object
#   2. Static methond: We dont need an oject to call these methods. We can call directly through class



# Example 2:    ------Instance VS Static methods-----
print("\n------Instance VS Static methods-----")
class MyClass2:
        def m1(self):       # this self represent the class, its not an argument
            print("This is instance method...")

        @staticmethod               #it is called annotation
        def m2(self,num):     #In static method, self represents an argument
            print("This is a static method...")
            print(self,num)
    # which ever method is created by staticmethod annotation is called static method

mc=MyClass2()
mc.m1()
mc.m2(100,200)      # we need to pass two argument, one for self and other for num
MyClass2.m2(10,20)  # Calling static method direclty using class not through object

# --------Variables----------
print("\n--------Variables----------")
#   1. global variables
#   2. Class Variables
#   3. Local Variables

# Example 3 ------- How to access Class variables inside a method
class MyClass3:
    a,b=10,20   # class variables
    # we cannot directly access the class variables inside the method
    def add(self):
        # print(a,b) ---- cannot access
        print(self.a+self.b)
    def mul(self):
        print(self.a*self.b)
mc=MyClass3()
mc.add()
mc.mul()

# Example 4 -------- Access Global,local, class variables with same name

a,b=10,20
class MyClass4:
    a,b=15,25
    def add(self,a,b):
        print("Local Var: ",a+b)        #Local variable
        print("Class Var: ",self.a+self.b)      # class variable
        print("Global var: ",globals()['a']+globals()['b'])     # global variable

mc=MyClass4()
mc.add(100,200)

#two types of variables intsance variable and class variable
# class variables--- variables defined immideialty inside class,,,,it remains same no matter how many objects we create
# Instance variables-- variables defined under constructor are called instance variables,,, it differs for each object

print("----------class variables VS instance variables--------")
class cal:
    num=100
    def __init__(self,a,b):
        self.firstnumber=a        #instance variables----firstnumber
        self.secondnumber=b        #instance variables----secondnumber
        print("I am called automatically when object is created")

#self--- inside the methods--- obj 'object' is passed as first argument which is called as self
    def sum(self):
       # return (self.firstnumber+self.secondnumber+ num) throw error as to call num we need call using (self.num or cal.num)
        return self.firstnumber+self.secondnumber+ cal.num

obj1=cal(2,3)
obj2=cal(4,5)
print(obj1.sum())
print(obj2.sum())

