# Method overriding-its only possible in inheritance
# It is used to change the behavior of existing methods and there is a need for at least two classes for method overriding.

# Example 1: ---------Overriding variables----------

class A:
    name="John"

class B(A):
    name="scott"
    def test(self):         # we need to create another method
        print(super().name)         # accessing variables of parent class
obj=B()
print(obj.name)       # overriding variables, it will print the recent name
obj.test()


# Example 2: -----------Overriding methods------
print("\n-----------Overriding methods------")
class A1:
    def display(self):
        print("This is a parent method...")

class B1(A1):
    def display(self):
        print("This is a child method..")
obj1=B1()
obj1.display()

# if we want to do some modification in parent class, we will recerate that method in child class is called method overrind

# Example 3:

class Bank:
    def rateofIntereset(self):
        return 0
class XBank(Bank):
    def rateofIntereset(self):
        return 10
class YBank(Bank):
    def rateofIntereset(self):
        return 12
objx=XBank()
print(objx.rateofIntereset())

objy=YBank()
print(objy.rateofIntereset())


