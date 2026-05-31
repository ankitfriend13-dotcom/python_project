#file= open('C:/Users/Ankit/PycharmProjects/pythonProject/practice/text1')

# #print(file.read(5))
# # line=file.readline()
# # while line!="":
# #     print(line)
# #     line=file.readline()
#
# print(file.readlines())
# file.close()

#instead of using open as we have to first open the file and then close we can use "with open"


#read the file and store all the lines in list
# reverse the list and then write the list back to the file

with open('/Day 10/practice/text1', 'r') as reader:
    content=reader.readlines()  #inital ['apple\n', 'bat\n', 'cat\n', 'dog\n', 'elephant\n', 'fish\n']
    reversed(content)
    with open('/Day 10/practice/text1', 'w') as writer:
        for line in reversed(content):
            writer.write(line)