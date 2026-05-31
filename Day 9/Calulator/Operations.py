# modules---- collection of functions,classes (variables + methods)
# if we create a module of class without class is called collection of functions


# we are going to call functions from cal.py into this module

# Example 1:


import cal          # In this we are importing cal

print("--------Importing cal module----------")
cal.add(10,20)      # To use the functions, we need to mention
cal.mul(2,3)                # module_name.function_name


# Example 2:        -------Importing the specific functions-----

from cal import sub,divi

print("\n-------Importing the specific functions-----")
sub(20,5)
divi(6,2)

# Example 3:    --------------importing everything from cal module-----

from cal import *           # importing everything from cal module

print("\n---------importing everything from cal module-----")
add(20,50)
sub(60,40)
divi(8,2)


