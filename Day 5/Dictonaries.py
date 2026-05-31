# It is an another collection which is mutable
# It is unindexed and unorder
# They are written in curly braces with key:value pair
# Values can be duplicate but keys cannot be duplicate
# {key:value}

mydic={101:"x",102:"y",103:"z"}

print(mydic)

#   Example 2

mydic={
    "Brand":"Hyundai",
    "Model":"i10",
    "Year":2022
}

#how to access
print(mydic["Brand"])

# using .get()
print(mydic.get("Model"))

#how to chnage value

mydic["Year"]=2021
print("Changed the year: ",mydic)

#for loop

for i in mydic:
    print(i)    #print only keys

for i in mydic:
    print(mydic[i])     #print only values

for i in mydic.values():
    print(i)    #   print only values

for x,y in mydic.items():
    print(x,y)      #print keys along with the value

