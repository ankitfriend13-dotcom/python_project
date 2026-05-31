# a collection which is unordered and unindexed
# Set is mutable
# A set is written in curly braces {}
# A set doesn't contain duplicate values

myset={"apple","banana","orange","Cherry"}
print(myset)    # output will be unordered

# Accessing values from set
# only through for loop we can access set values

for i in myset:
    print(i)

# we cannot access any particluar value from an index

# To check the value present in set

if "banana" in myset:
    print("Banana is preset")
else:
    print("Not preset")

#or
print("banana" in myset)    # output will be a boolean

# How to add items

myset.add("Mango")
print("Mango added to the set: ",myset)

# More set functions

# len()
# .update([element1, element2]) -- can add multiple elements
# .remove(element) -- to remove items from set
# .discard()    --  used to remove items from set

"""remove VS dicard  -- if we try to remove element which is not present,
then remove() will throw an error but discard() will not throw any error"""

# len()
print("Number of elements: ",len(myset))

#.update()
myset.update(["Papaya","Grapes"])
print("updated set: ",myset)

#.remove()
myset.remove("Papaya")
print("Removed element Papaya: ",myset)

#when trying to remove items which is not present
# myset.remove("Coconut")         #it will give error as the element is not present

#.discard()
myset.discard("Grapes")
print("Element discarded Grapes: ",myset)

#when trying to discard() when element is not present
print(myset.discard("Papaya"))         #it will not throw any error


# clear()   --  it will clear the values from set, but set variable will be present
# Use "del myset" to delete the set variable along with the data
# union(setname)   --   used to join two set
# using update() to join two set

myset.clear()
print(myset)    #empty set will be shown, i.e., set variable is still present

#to delete the whole set along with variable and elmenets

del myset
# print(myset)    #it will give error as myset has deleted and varibale is not defined

# .union()
print("-------------Union of two set---------")
myset1={"Mango","Apple"}
myset2={"Banana","Kiwi"}

print(myset1.union(myset2))

# update() to join two set
print("----------------Update() to join two set----------")
myset3={"Grapes","Pineapple","Orange"}
myset1.update(myset3)
print("myset1 joins with myset3",myset1)

