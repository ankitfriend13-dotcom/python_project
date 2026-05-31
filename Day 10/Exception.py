# what is an execption

# error vs exception

# error- It is a programming mistake, ex- syntax error or logical error
# Logical error- we are getting an output but the output is incorrect
# Sytanx error - it occurs coz of wrong sytanx, detected during compile time
# we can fix these errors in programming


# exception- it usually occurs bcoz of user input
    # ex- division of two numbers, and user provided 10,0 input which will give infinite output
    # so such things comes under exception

# exeception is an abnormal condition which disrupts the normal flow of the program

# how exception is going to affect the program
    # suppose there is one line in the code which is causing an exception and coz of it our program will terminate and rest code will not execute

# examples:---
        # a=50/0    ---     zero division error
        # s= none  print(s.len())   --- attribute error


# try   except      else    finally


# execute---    execute only when exception occurred
# else  ----    excute only if there's no exception
# finally---    always execute

# else and finally are optional,
# try should always followed by except block

# Example 1:    --- Try and except----

print("--------------Try and except----")
print("This is the starting point of program...")
print("another starting point of program..")
print("One more")
try:
    print(x)
except:
    print("Exception occured.......")
print("This is the end of program")
print("End of program")


# Example 2:
print("\n---------Zerodivision error--------")
print("Program in progress..")
try:
    10/0
except ZeroDivisionError:
    print("Exception occurred..")
print("Program completed")

# We can also mention multiple except blocks
# If we dnt know the exception name, we can just write except, no need to mention exception name

# Example 3:        ---------multiple except blocks----

print("\n------Multiple except block - try,except,else and finally------")

try:
    num1,num2=10,-0
    result=num1/num2
    print("result is: ",result)
except ZeroDivisionError:
    print("Thrown ZerodivisionError exception..")
except SyntaxError:
# In python sometimes error and exceptions are considered sometime.
    print("Thrown SyntaxError...")

except:
    print("Unknown Exception occurred..")
else:                                   # when there is no exceptions then else block will get executed
    print("No execptions....")
finally:                                # it will always execute..
    print("Always execute...")








