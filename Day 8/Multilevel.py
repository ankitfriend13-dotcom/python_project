# Example 1:

class A:
    x,y=10,20
    def m1(self):
        print(self.x+self.y)

class B(A):
    a,b=200,100
    def m2(self):
        print(self.a-self.b)

class C(B):
    i,j=2,3
    def m3(self):
        print(self.i*self.j)

obj1=C()
obj1.m1()
obj1.m2()
obj1.m3()

# Example 2

class A1:
    def m1(self):
        print("This is a parent class..")

class B1(A1):
    def m2(self):
        print("This is first child class...")
class C1(A1):
    def m3(self):
        print("This is second child class...")
obj2=B1()
obj3=C1()
obj2.m1()
obj2.m2()
obj3.m3()
#obj2.m3()
obj3.m1()
#obj3.m2()

# Example 3
print("\n------One more hierarchy ------")
class A2:
    x,y=10,20
    def m1(self):
        print(self.x+self.y)
class B2(A2):
    a,b=200,100
    def m2(self):
        print(self.a-self.b)
class C2(A2):
    i,j=2,3
    def m3(self):
        print(self.i*self.j)
obj4=B2()
obj5=C2()

obj4.m1()
obj4.m2()
#obj4.m3()
obj5.m1()
#obj5.m2()
obj5.m3()