# positional arguments
# keyword arguments

# Example 1:
def fun1(i,j):
    print(i,j)
print("----Positional argument VS keyword-----")
fun1(10,20)             # Positional arguments
fun1(j=30,i=40)         # Keyword arguments


# Example 2:   --   Assigning default values to positional arguments

def fun2(i,j=10):
        print(i,j)
print("\n----Assigning default values to positional arguments---")
fun2(100,200)       # it will override the default value assigned in function
fun2(150)           # i will assigned 150


# Example 3: Using positional and keyword argument together
print("\n----------Using positional and keyword argument together-----")

def fun3(a,b,c):
    print("a=",a,"b=",b,"c=",c)

fun3(10,20,30)          #positional argument
fun3(a=1,b=2,c=3)       #keyword argument in sequence
fun3(c=300,a=100,b=200)    # keyword argument without any sequnece
fun3(10,20,c=30)          #Positional and keyword arguments together
# fun3(c=100,200,300)        # Wrong statement as keyword argument should be mentioned after positional
# fun3(10,20,b=30)            #logical error, as b has already assinged '20' by positional and we are again assigning it through keyword


# Example 4 -- returing multiple argument
print("\n-----------Returning multiple arguments---")
def fun4(a,b):
    if a>b:
        return a,b
    else:
        return b,a

result=fun4(10,20)
print(result)
print(type(result))             #function is returing multiple values as tuple


