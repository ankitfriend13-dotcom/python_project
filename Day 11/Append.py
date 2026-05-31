# Append

#print("\n-------readline()--------")
f=open('E:\OneDrive\Documents\Python_txt\myfile.txt',"a")   #opened in append mode

f.write("\nThis is the third line")
f.close()


# Looping and reading data

# Example :

print("\n-------Using loop statement to read the data-----")
f=open('E:\OneDrive\Documents\Python_txt\myfile.txt',"r")   #opened in read mode

for i in f:
    print(i)

f.close()




