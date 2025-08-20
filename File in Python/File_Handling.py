# File Modes(t,b,r,w,a,r+,w+,a+)

# Opening Files 
# file = open('example.txt','w')
# file.write('algobangla')
# file.close()

# Reading Files
# file = open('example.txt','r')
# a = file.read()
# print(a)
# print(file.readline())
# file.close()


# append mode
# file = open('example2.txt','a')
# file.write('\nhello algobangla')
# file.close()

# Renaming Files
# import os
# os.rename('example2.txt','new.txt')

# os.rename('new.txt','example2.txt')

# Deleting Files
# import os
# os.remove('example2.txt')

# File Modes(t,b,r,w,a,r+,w+,a+)
# r+ mode
# file = open('example.txt','r+')
# file.write('AlgoVai')
# file.seek(0)
# print(file.read(5))
# file.close()

# w+ mode
# file = open('example.txt','w+')
# file.write('AlgoVai')
# file.seek(0)
# print(file.read(4))
# file.close()

# a+ mode 
# file = open('example.txt','a+')
# file.write(' python2')
# file.seek(0)
# print(file.read())
# file.close()


# Using with Statement
# with open('example.txt','w') as file:
#     file.write('123')


# Create Directory
# import os
# os.mkdir('New Folder')

# Creating File in Directory/writing File
# file = open(r'New Folder\test1.txt','w')
# file.write('algobangla23')
# file.close()

# Reading File
# file = open(r'New Folder\test1.txt','r')
# a = file.read()
# print(a)
# file.close()


# import os
# os.mkdir('New Folder/New1')

# Creating File in Directory/writing File
# file = open(r'New Folder\New1\simple1.txt','w')
# file.write('Simple Work')
# file.close()

# Reading File
# file = open(r'F:\Python Code\Functions.txt','r')
# a = file.read()
# print(a)
# file.close()


# Renaming File 
# import os
# os.rename(r'New Folder\test.txt',r"New Folder\simple3.txt")

# Deleting File
# import os
# os.remove(r"New Folder\simple3.txt")

# Listing File
# import os
# a = os.listdir(r'New Folder\New1')
# print(a)


# Current Working Directory
import os
a = os.getcwd()
print(a)

# Renaming Directory
# import os
# os.rename(r'New Folder\New1',r'New Folder\Simple Folder')

# import os
# os.renames(r'New Folder\Simple Folder','SimpleFolder1')

# Deleting Directory
# import os
# os.rmdir('SimpleFolder1')




