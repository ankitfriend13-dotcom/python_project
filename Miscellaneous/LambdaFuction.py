# Lambda function
# a function which has no name, is know as lambda function also know as anonymous function

# it is similar to the ternary operator in c ++
# syntax    --  lambda arguments: expression


# Example 1:
print("----Passing single value---")
x= lambda a: a+10
print(x(5))         # here x act as a function and 5 is the value of a


# Example 2:
print("\n-------passing two values----")
y= lambda a,b:a*b
print(y(2,3))

# Example 3:
print("\n-----Passing mutliple value")
z=lambda a,b,c:a+b+c
print(z(1,2,3))