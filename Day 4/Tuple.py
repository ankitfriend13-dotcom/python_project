# tuple are similar to list but are immutable
# allow dulicate values

tuple2=(1,2,3,4)
tuple3=(1,2,3,4)

print(id(tuple2),id(tuple3))        #both the tuples are stored at same location as both has same value, i.e., they are immutable

# Ways to create tuples

tuple1=("Apple","Orange","Banana","Mango")

print("Tuple1: ",tuple1)


#how to access elements

# Approach 1
print(tuple1[1])

# Approach 2
print(tuple1[-1])

# Approach 3
print(tuple1[1:4])

print(tuple1[0:4:2])


# Tuple vs list

"""
    Tuples are immutable( we cannot modify the values at particular location
    1- We cannot modify existing value
    3- We cannot append new value
    4- We cannot inset a new value
    5- We cannot remove a value

List are mutable so we can change the values

Tuples are more safer as no one can change the values
"""

# By default tuples doesnt allow to chnage the values as it is immutable

# we can change the values indirectly

#tuple------> list(modify)----> tuple

# first we need to convert the tuple into list

print("--------How to modify tuple indirectly----")
print("Original Tuple: ",tuple1,id(tuple2),tuple2)
mylist=list(tuple2)

mylist[0]="Orange"      # we have modified the list value

tuple2=tuple(mylist)

print("Modified tuple: ",tuple2)
print(id(tuple2))

# for loop in tuples

print("---------For loops------")

for x in tuple1:
    print(x)

# TO check if certain item is present in tuples

print("-----To check the presence of certain elements----")

if "Banana" in tuple1:
    print("Item is present")

else:
    print("Not present")

# more functions for tuple

print(len(tuple1))
