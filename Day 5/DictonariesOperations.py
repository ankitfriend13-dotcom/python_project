# to check if key exist in dictionary or not

mydic={
    "Brand":"Hyundai",
    "Model":"i10",
    "Year":2022
}

x="Brand"

if x in mydic:
    print("Present")
else:
    print("Not present")

# -----OR----

print("Model" in mydic)     #only to check key

print("i10" in mydic.values())  # to check values

# len()
print("Number of items in dic: ",len(mydic))


# How to add elements in dictionary
mydic["Color"]="Red"
print("New item added: ",mydic)

# we cannot add multiple items at one time so have to write the above statement evrytime

# pop() How to remove
mydic.pop("Year")
print("Year poped using pop(): ",mydic)

# del keyword

del mydic["Color"]
print("Color deleted using del keyword: ",mydic)

# .clear()
mydic.clear()
print(mydic)        # clear the items from dictionary but variable will be present

# del keyword---- deleting the whole dicitionary along with the variable
del mydic
print(mydic)        #error will come

