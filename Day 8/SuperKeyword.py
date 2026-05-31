# Super keyword
"""
    It can be used in 3 ways:
        1. to invoke parent class methods
        2. to invoke parent class vairables
        3. To invoke parent class constructor
"""

# Example 1:    ---- Invoking parent class method-----

class A:
    def m1(self):
        print("This is method from A")
class B(A):
    def m2(self):
        print("This is method from B")
        super().m1()
obj=B()
obj.m2()

# Example 2:    --------Invoking parent class variables-------

print("\n--------Invoking parent class variables-------")
class A1:
    a,b=10,20

class B1(A1):
    i,j=100,200
    def m(self,x,y):

        # super().a + super().b -- parent class variables and can be also accessed as self.a + self.b
        print("self.a + self.b: ",self.a +self.b)
        print("super().a+super().b: ",super().a+super().b)

        return (x + y), (self.i + self.j)   # x+y   --  local variables         # self.i+self.j --  class variables

obj2=B1()
sum=obj2.m(1,2)
print("Addition: ", sum)


# Example 3:        ---- Accessing variables with same name-----
print("\n---- Accessing variables with same name-----")

a,b=15,20
class A2:
    a,b=10,20

class B2(A2):
    a,b=100,200
    def m(self,a,b):
        print("method var: ",a+b)                           # local variables
        print("child class var: ",self.a+self.b)            #child class variables
        print("Parent class var: ",super().a+super().b)     # Parent class variables
        print("Global var: ",globals()['a']+globals()['b']) # Global variables

obj3=B2()
obj3.m(1,2)


# Example 4: ----------Invoking parent Construtors------

print("\n----------Invoking parent Construtors------")
class A3:
    def __init__(self):
        print("Constructor from A")

class B3(A3):
    pass
obj4=B3()           # here constructor of parent class wil get invoked automatically

# Example 5: --------------Invoking parent Constructor when child also has one constructor----
print("\n-----Invoking parent Constructor when child also has one constructor----")
class A4:
    def __init__(self):
        print("This is a parent class construtor")

class B4(A4):
    def __init__(self):
        print("This is a child class constructor")
        super().__init__()          #invoking parent class constructor
        A4.__init__(self)            # another apporach


obj5=B4()

# In this example, we have on constructor in B4 class, so during obejct creation constructor of child class will get called
# To invoke constructor of parent class we need super() keyword




