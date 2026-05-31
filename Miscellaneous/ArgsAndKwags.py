"""
*arg- *args allows you to do is take in more arguments than the number of formal arguments that you previously defined

**kawargs--- A keyword argument is where you provide a name to the variable as you pass it into the function.
means, we can pass the valune in key:value pair



"""


#------------------arg----------

print("-----------------Arg----------")

def myFun(*argv):
    for arg in argv:
        print(arg)
myFun('Hello', 'Welcome', 'to', 'GeeksforGeeks')


#---------------------kwrags---------------

print("---------------------------------kwargs------------------")
def myFun(**kwargs):
    for key, value in kwargs.items():
        print("%s == %s" % (key, value))

    print(kwargs.items())

myFun(first='Geeks', mid='for', last='Geeks')

#----------When passing arg and kwargs together

def myFun(arg1, **kwargs):
    for key, value in kwargs.items():
        print("%s == %s" % (key, value))            #it will print on kwargs in key value


myFun("Hi", first='Geeks', mid='for', last='Geeks')
