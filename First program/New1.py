print("Hello")

x=100
y=10.5
s='welcome'
print(x,y,s)
print(type(x),type(y),type(s))


# how to assign multiple variables in single line

x,y,s=20,2.5,'welcome'
print(x,y,s)

# how to assign multiple variables with same value
a=b=c=100
print('a=',a,'b=',b,'c=',c)

# how to swap variables
x=1
y=2
print(x,y)
y,x=x,y
print('after swap',x,y)

# type casting

age=22
print(age)
print('Your age is', str(age))

# Feature of python- dynamically type programming language
a=100
a='Welcome'

print(a)    #basically no need to define data types, based on type of data it will automatically define
# the variables can any type of data, so data type can be changed later


#-----------------------------------------Day2----------------------------------------

#delete keyword -- del
a=100
b=200
print(a,b)
del a
print(a)    #it will give error as 'a' variable is not defined
print(b)



