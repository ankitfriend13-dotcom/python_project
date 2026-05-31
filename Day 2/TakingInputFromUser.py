#input() method is used to take input from user
# by default the input value is a string, so we need to use type conversion

num1=input('Enter the first number ')
num2=input('Enter the second numner ')
print(type(num1))
print(type(num2))

print(num1+num2)    #output will be sum of two strings
print(int(num1)+int(num2))  # type conversion

# similarly for float

num1= float(input("Enter the first float number "))
num2=float(input("Enter the sceond float number "))
print('addition of float number', num1+num2)