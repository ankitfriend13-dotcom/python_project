# destructors: Destructors are called when an object gets destroyed.
"""
    In Python, destructors are not needed as much as in C++ because
    Python has a garbage collector that handles memory management automatically.

"""

class A:
    def __init__(self):
        print("Constructor called")
    def __del__(self):
        print("Object destroyed")
obj=A()
del obj

