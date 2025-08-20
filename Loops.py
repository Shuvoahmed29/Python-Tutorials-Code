# Iterating Over a List
"""
print("For loop")
numbers = [1,2,3,4,5,6,7]
for x in numbers:
    print(x)

print("----While loop--------")
idx = 0
while idx<len(numbers):
    print(numbers[idx])
    idx+=1
"""

# Iterating Over a String
"""
print("For loop")
str = "AlgoBangla29"
for x in str:
    print(x)

print("----While loop--------")
idx = 0
while idx<len(str):
    print(str[idx])
    idx+=1
"""

# Using range() Function
"""
print("For loop")
for x in range(1,11,3):
    print(x)

print("----While loop--------")
start = 1
end=11
while start<end:
    print(start)
    start+=3
"""

# Using itertools 
"""
import itertools as it
print("For loop")
for x in it.count():
    if x==20:
        break
    else:
        print(x)
"""


# Iterating Over a Dictionary
"""
dic = {
    'name':'algobangla29',
    'address':'Bangladesh',
    '123':True,
    'number':45678,
    12.30:126
}
print("For loop")
for x in dic:
    print(x,": ",dic[x])

print("----While loop--------")
keylist = list(dic.keys())
idx = 0
while idx<len(keylist):
    print(keylist[idx]," : ",dic[keylist[idx]])
    idx+=1
"""

# Iterating Over a Set
"""
Set = {1,1,1,1,1,1,2,3,4,5,6,7}
print("For loop")
for x in Set:
    print(x)

print("----While loop--------")
SetList = list(Set)
idx = 0
while idx<len(SetList):
    print(SetList[idx])
    idx+=1
"""


# Using break Statement
"""
print("For loop")
for x in range(1,11,1):
    if x == 5:
        break
    else:
        print(x)

print("----While loop--------")
start = 1
end=11
while start<end:
    if start == 5:
        break
    else:
        print(start)
    start+=1
"""
# Using continue Statement
"""
print("For loop")
for x in range(1,11,1):
    if x == 5:
        continue
    else:
        print(x)

print("----While loop--------")
start = 0
end=10
while start<end:
    start+=1
    if start == 5:
        continue
    else:
        print(start)
"""




