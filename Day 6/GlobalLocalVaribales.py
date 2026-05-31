# Example 1

global_var=20       #globale variable
# global variable can be created before or after the function
def fun():
    local_var=40        # local varibale
    #local variable can be accessed only within the function
    print("Local variable: ",local_var)
    print("Global var: ",global_var)        # global variable can be accessed in a function also

fun()       # function calling


# Example 2
xy=100      # gloable var

def cool():
    xy=200
    print("Local value: ",xy)       #going to print value of local var
cool()

# Example 3 --  how to access global variable inside fun

print("\n --------------How to access global var inside a fun---------")
xy=100
def func():
    global xy           # define if the variable is global
    xy=200              # changed the value of globale variable
    print("Global value changed inside fun: ",xy)

func()
print("Global var accessed from outside the fun: ",xy)


# Example 4     -- How to define global var
print("\n--------Creating global variable inside a fun and accessing from outsie----")
def fun2():
    global x
    x=10
    print("X inside the fun: ",x)
fun2()
print("X outside the fun: ",x)