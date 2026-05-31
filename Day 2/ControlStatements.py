# conditional statements
# if  if...else.... elseif


age=int(input("Please enter the age "))
if age>=18:
    print("Eligible for vote ")
else:
    print("Not eligible for vote ")


#example2

print("--------Example 2--------")

if True:
    print("True condition")
else:
    print("Flase condtion")

if False:
    print("True condtion")      # if statement takes true boolean value,
                                # so if we pass false, it consider as wrong statement

else:
    print("False condition")

# Example 3
# even or odd number
print("------------Example 3---------")

num=int(input("Please enter the num to check "))

if num%2==0:
    print("%d is a Even number" %num)
else:
    print("Given number is an odd number")

# Example 4
# if else in singe line

print("------------Example 4--------")

print("Even number") if num%2==0 else print("odd number")

#multiple print statements in single line
print("mulitple print statement in single line")
a=20
{print("hello"),print("python")} if a>=10 else {print("Hi"),print("Java")}

# Example 5
# multiple conditions using elif

print("---------------Example 5----------")

weekno=7
if weekno==1:
    print("Sunday")
elif weekno==2:
    print("Monday")
elif weekno==3:
    print("Tuesday")
elif weekno==4:
    print("Wednesday")
elif weekno==5:
    print("Thrusday")
elif weekno==6:
    print("Friday")
else:
    print("Saturday")

