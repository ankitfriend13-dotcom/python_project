# how to access the list

l=[1,2,3,4,5]

print(l[0])
print(l[4])

#list slicing
# list[start index:lastindex:steps]
print("----------------List slicing-----------------")
list1=[2,5,4,3,6,7,8,10,9,20,13]
print(list1[1:9])
print(list1[:9])    # start index is optional, if omitted it will be 0
print(list1[2:])    #end index is also optional, if omitted it will be last index
print(list1[1:9:2])


# for loop
print("--------------for loop----------")

list=[1,2,3,4,5]

for i in list:
    print(i)


# common operations
# 'in' 'not in' '+' '*'
# len() max() min() sum()
list1=[2,3,4,1,32]
print("----------------------------List operations--------------")
print(2 in list1)   # output will be boolean
print(33 not in list1)
print(len(list1))
print(max(list1))
print(min(list1))
print(sum(list1))   # it will add all the varibales of list

list2=["a","b","f","x"]
print("sum of list2",sum(l))

print(list1+[34,35,89])
print(list1*2)      # print the list twice


# commonly used list methods with return type

# append(x:object)  -- Adds an element x to the end and returns none
# count(x:object)   -- returns the number of times element x appears
# extend(l:list)    -- appends all the elemenst in 'l' list
# index(x:object)   -- returns an element x at a given index
# remove(x:object)  -- removes the first occurrence of element x from the list
# reverse()     --  reverse the list
# sort()    --  sorts the elements in asecding order
# pop(i)    -- removes the element at the given position

list3= [3,4,5,1,3,7,9,12,18,5]
print("---------More list methods---------")
list3.append(20)        #append can take only one argument
print("Append: ",list3)
print(list3.count(3))

list3.insert(8,20)
# list.insert(index,element)
print("Insert function (8th index,element 20): ",list3)

l=[21,8]
list3.extend(l)
print("Extend 21,8: ",list3)

print("Element at index 9: ",list3.index(9))

print("Element removed from index 9: ",list3.remove(9))

print("Original: {}".format(list3))
list3.reverse()
print("Reverse: {}".format(list3))

list3.sort()
print("Sorted: ",list3)

print("Popped element: ",list3.pop())   # by default removes only the last element
list3.remove(12)                        # can remove any specific element
print("Removed element 12: ",list3)


list3.clear()
print(list3)
