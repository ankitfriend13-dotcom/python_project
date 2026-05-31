# Example 1:

def enterage(num):
    if num<0:
        raise ValueError("Only integers are allowed")
    elif num%2==0:
        print("Even")
    else:
        print("Odd")

num=-1

print("Check if number is odd or even")

try:
    enterage(num)
except ValueError:
    print("Value error exception occurred and handled")

print("program completed")