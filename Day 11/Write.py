# File handling : we use file handling to read or write data from or to a file

# following are the operations that we can do
        #   opening a file
        #   closing a file
        # writing data in to file
        # reading data from file
        # appending data to file
        # looping through the data using loop

# open format--     f=open(filename, mode)
# close format--    f.close()
        # where f is a file pointer

# there are three different modes of opening a file
        # 1. "r"    open a file for read only
        # 2. "w"    open a file for writing. If file already exists its data will be cleared
                # otherwise new file will be created
        # 3. "a"    opens a file in append mode i.e., to write data to the end of file

# Example 1:

file=open('E:\OneDrive\Documents\Python_txt\myfile.txt','w')         # open for writing mode
# file is a variable which points to the particular file

file.write('This is My first Line\n')     # writing statement in file
file.write('This is My Second Line')

file.close()        # for closing file

# adding \n will write the data in new line



