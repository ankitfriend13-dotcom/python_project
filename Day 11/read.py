# reading data from file

# three methods are used for it
    #1. read([numner])  --  return specified number of characters from file. If omitted it will read entire content of file
    #2. readline()      --  Return the next line of the file
    #3. readlines()     -- read all the lines as a list of strings in the file

# Example 1: ------reading all the data at once---

f=open('E:\OneDrive\Documents\Python_txt\myfile.txt',"r")   #opened in reading mode
#f.read()    #it will read all the content

print(f.read())     # priting the lines of the file
f.close()

# Example 2:

print("\n-----------------reading 10 words from the file------")
f=open('E:\OneDrive\Documents\Python_txt\myfile.txt',"r")   #opened in reading mode
print(f.read(10))       # .read(number) -- reads given number of character from the line
f.close()


# Example 3:

print("\n----------readlines()-------")

f=open('E:\OneDrive\Documents\Python_txt\myfile.txt',"r")   #opened in reading mode
print(f.readlines())       # .readlines()-- read entire content of file at once and return the lines in list format
#a=f.readlines()
#print(a)
f.close()

# Example 4:
print("\n-------readline()--------")
f=open('E:\OneDrive\Documents\Python_txt\myfile.txt',"r")   #opened in reading mode
print(f.readline())         # readline()    --   read the first line
f.close()