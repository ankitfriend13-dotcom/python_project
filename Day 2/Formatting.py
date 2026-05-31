#formatting outputs
#approach 1
age,name,sal=28, "john", 40000
print(age,name,sal)

#approach 2
print("age is: %d name is: %s salary is: %g" %(age,name,sal))

#approach 3
print("age is: {} name is: {} salary is: {}" .format(age,name,sal))  #data should be in sequence otherwise it can take any data type
