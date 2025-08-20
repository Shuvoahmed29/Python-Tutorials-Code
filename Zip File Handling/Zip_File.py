# Create a Zip file.
# import zipfile

# with zipfile.ZipFile('NewZip.zip','w') as zip:
#     zip.write('simple1.txt')
#     zip.write('simple2.txt')

# Extract all files from Zip/Unzip
# import zipfile
# with zipfile.ZipFile('NewZip.zip','r') as zip:
#     zip.extractall('Extreacted')

# All file List.
# import zipfile
# with zipfile.ZipFile('NewZip.zip','r') as zip:
#     a = zip.namelist()
#     print(a)

# Extract file from Zip.
# import zipfile
# with zipfile.ZipFile('NewZip.zip','r') as zip:
#     zip.extract('simple1.txt','New Extract')


# Appending Files to an Existing Zip File.
# import zipfile
# with zipfile.ZipFile('NewZip.zip','a') as zip:
#     zip.write('simple3.txt')


# Read the contents of a Zip file without extracting.
# import zipfile
# with zipfile.ZipFile('NewZip.zip','r') as zip:
#     with zip.open('simple2.txt') as file:
#         print(file.read())

# Directory to Zip File.
# import shutil

# shutil.make_archive('Python','zip',r'F:\Python Code')

# Reading Files from a Zip Archive.
# import zipfile
# with zipfile.ZipFile('Python.zip','r') as zip:
#     with zip.open('File in Python/New Folder/test1.txt') as file:
#         print(file.read().decode())

# Unpack archive/Unzip
# import shutil

# shutil.unpack_archive('Python.zip','NewFile')

# Compressing a Single File.
# import shutil
# shutil.make_archive('Test','zip','.','simple1.txt')

# All information about a Zip file.
# import zipfile
# import datetime
# with zipfile.ZipFile('Python.zip','r') as zip:
#     # zip.printdir()
#     for info in zip.infolist():
#         print(info.filename)
#         print("Orginal Size: ",info.file_size,'bytes')
#         print("Compress Size: ",info.compress_size,'bytes')
#         print("Modified: ",datetime.datetime(*info.date_time))
#         print()





