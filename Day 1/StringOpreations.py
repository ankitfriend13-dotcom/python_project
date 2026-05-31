# '+' '*'

str="welcome"

print(str+' to python')
print(str*5)


#slicing string

print(str[1:3])     # str[starting:ending:steps]
print(str[0])
print(str[0:7:2])

# ord()-- returns ASCII code of character
# chr()--- returns character represented by a ASCII number

print("a= ",ord('a'), "A=",ord('A'))
print("Z: ",chr(90))

# len()-- returns length of string
# max()--- returns the maximum ASCII value in string
# min()--- returns the mnimum ASCII value in string

print(len(str))
print(max(str))
print(min(str))


#in and not in operators used to check the existence of string in another string

print('come'in str)     #returs the boolean value
print('come' not in str)    # reutrns the False boolean value

#string comparison
# <,>,,<=,>=,==,!=
#comparison is based on ASCII value

print("time"=="tie")    #returns flase boolean value
print("free"!="freedom")    #returns True boolean value
print("z">"a")
print("a"<"A")

# more string opreations

s='Python'

for i in s:
    print(s)        #s will get printed 6 times(number of character in s)



