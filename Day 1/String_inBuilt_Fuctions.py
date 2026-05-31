#testing string
#in built methods in python

# isalnum() -- returns True if string is alphanumeric
# isalpha() --  returns True if string contains only alphabets
# isdigit() --  returns True if string contains only digit
# isidentifier()--rturns True if string is valid identifier
#--A valid identifier cannot start with a number, or contain any spaces,,it only contains alphanumeric letters (a-z) and (0-9).--

# islower() --  returns True if string is in lower case
# isupper() --  returns True if string is in upper case
# isspace() --  returns True if string contains only space

s = "Welcome to Python"

print("Welcome to Python isalpha() ", s.isalpha())
print("Welcome to Python isalnum() ",s.isalnum())
print("Welcome to Python isdigit() ",s.isdigit())
print("Welcome to Python isidentifier() ",s.isidentifier())
print("Welcome to Python islower() ",s.islower())
print("Welcome to Python isupper()",s.isupper())
print("Welcome to Python isspace() ",s.isspace())

print("Welcome isalpha() ", "Welcome".isalpha())
print("123456 isdigit() ",'123456'.isdigit())
print("welcome islower() ",'welcome'.islower())
print("WELCOME isupper()",'WELCOME'.isupper())
print("WELCOME isidentifier()",'WELCOME'.isidentifier())



# searching substrings
# endswith("element")    --  returns True if string ends with the provided substring
# startswith("element")  --  returns True if string stats with the provided substring
# count()   --  Counts the number of substring present in a string
# find("element")    --  Returns the lowest index from where the substring starts, if not found returns -1
# rfind("element")   --  Returns the highest index from where the sub string start, if not found returns -1

s = "Welcome to python"
print("Welcome to python endswith('thon') ",s.endswith('thon'))
print("Welcome to python startwith('good') ",s.startswith('good'))
print("Welcome to python count('o') ",s.count('o'))
print("Welcome to python find('right') ",s.find('right'))
print("Welcome to python rfind('o') ",s.rfind('o'))

#converting strings
# capitalize()  --  Returns a copy of this string with only first capital letter
# lower()   --  returns string by coverting into lower case
# upper()   --  returns string by converting into upper case
# title()   --  returns string by capitalizing every first letter of every word in string
# swapcase()    --  returns string by converting upper case to lower and lower to upper
# replace(old,new) --  returns new by replacing old string by new

print("\n ------------Converting strings--------")
str1="welcome"
print("welcome -- capitalize()-> ",str1.capitalize())
print("WELCOME -- lower()-> ","WELCOME".lower())
print("welcome -- upper()-> ",str1.upper())
str2=" to python"
print("welcome to python -- title()-> ",str1+str2.title())

print("Welcome To Python -- swapcase()-> ","Welcome To Python".swapcase())
print("welcome+ to python-> ", str1.replace(str1,str1+str2))


