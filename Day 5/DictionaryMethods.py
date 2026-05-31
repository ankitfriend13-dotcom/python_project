
# .popitem()    --  returns randomly selected item from dictionary
# .clear()  --  delete everything from dictionary
# .keys()   --  returns keys in dictionary as tuples
# .values()     --  returns values in dictionary as tuples
# get(key)      --  return value of key, if key not found returns none, doesnt throw exception
# .pop(key)     --  remove the item from dictionary, if key not found error will occur

dict1={"nam1":"john","nam2":"Scott","nam3":"Clark","nam4":"Wayene"}

dict2={"Age1":20,"Age2":23,"Age3":28}
dict1.update(dict2)
print(dict1)

print(dict1.keys())
print(dict1.values())


