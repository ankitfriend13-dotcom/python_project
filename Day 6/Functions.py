# function declration
# function calling

# to create a function use keyword def --- definition is used to define a function

# Example 1
def fun():              # function declraion
    print("Hello")

fun()                   #function calling

# Example 2     --  function with argument
def fun(name):
    print("Hello ",name)

fun("John")

# Example 3         -- Function with two arguments
def cal(x,y):
    return(x+y)

sum=cal(10,20)
print(sum)              # print(cal(10,20)) --- result will be same

# Example 4

def fun():
    return

print("None is returned if the function is not returning anything: ",fun())

# Example 5

def fun():
    i=10
print("Even if function is not returing anything it will return none: ",fun())








