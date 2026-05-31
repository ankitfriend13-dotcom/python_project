#creating strings

#appraoch 1
name= "John"
print(name)

#approach 2

name2= str("welcome")
print(name2)

#strings are immutable, once the string is created it cannot be modified

str1="welcome"
str2="welcome"

# id() in-built fuction used to get the location

print(id(str1),id(str2))        #both the locations are same

str2=str1.upper()               #upper() lower() is in-built fuctions
print(str1,id(str1),'\t',str2,id(str2))

