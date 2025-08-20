# set = {1,2,3,4,5,1.9,'algo'}
# print(id(set))
# set.add(10)
# print(id(set))
# print(set)

# Set Methods:
# - add()
"""set = {1,2,3,4}
print(set)
set.add(19)
print(set)"""

# - clear()
"""set = {1,2,3,4}
print(set)
set.clear()
print(set)"""

#  - copy()
"""set = {1,2,3,4,5}
print(set)
x = set.copy()
x.add(100)
print(x)
print(set)"""

# - pop()
"""set = {1,2,3,4,5}
print(set)
set.pop()
print(set)"""

# remove(value)
"""set = {1,2,3,4,5}
print(set)
set.remove(3)
print(set)"""

# discard(value)
"""set = {1,2,3,4,5}
print(set)
set.discard(31)
print(set)"""

# update(list/tuple/set/dictonary)
# set = {1,2,3,4,5}
# print(set)
# list = [10,20,30]
# set.update([10,20,30])

# tuple = (10,19,15)
# set.update(tuple)
# set.update((10,19,15))
# set2 = {100,200}
# set.update(set2)
# set.update({100,200})

# dictonary = {
#     'name':'algobangla29',
#     'age':23,
#     'number':76387943
# }
# set.update(dictonary.keys())
# set.update(dictonary.values())

# print(set)


# - union() ->all
"""set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
set3 = {7,8,9,10}
print(set1)
print(set2)
print(set3)
result = set1.union(set2,set3)
print(result)"""


# - intersection() ->Common
"""set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
set3 = {7,8,9,10,5}
print(set1)
print(set2)
print(set3)
result = set1.intersection(set2,set3)
print(result)"""


# - intersection_update() ->on this set
"""set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
set3 = {7,8,9,10,5}
print(set1)
print(set2)
print(set3)
set1.intersection_update(set2,set3)
print(set1)"""

# - difference() ->substract
"""set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
# set3 = {7,8,9,10,5}
print(set1)
print(set2)
# print(set3)
ans = set1.difference(set2)
print(ans)"""

# - difference_update() ->on this set
"""set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
# set3 = {7,8,9,10,5}
print(set1)
print(set2)
# print(set3)
set1.difference_update(set2)
print(set1)"""


# - symmetric_difference() -> difference()+union()
"""set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
# set3 = {7,8,9,10,5}
print(set1)
print(set2)
# print(set3)
ans = set1.symmetric_difference(set2)
print(ans)"""

# - symmetric_difference_update() ->on this set
"""set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
# set3 = {7,8,9,10,5}
print(set1)
print(set2)
# print(set3)
set1.symmetric_difference_update(set2)
print(set1)"""


# - issubset()
"""set1 = {1,2,3,4,5}
set2 = {4,5}
print(set1)
print(set2)
ans = set2.issubset(set1)
print(ans)"""

# - issuperset()-100% matching
"""set1 = {'a','b','c'}
set2 = {'a','b','c'}
print(set1)
print(set2)
ans = set2.issuperset(set1)
print(ans)"""

# - isdisjoint()-0% matching
"""set1 = {'a','b1','c'}
set2 = {1,'b',1}
print(set1)
print(set2)
ans = set2.isdisjoint(set1)
print(ans)"""


# for Looping Through a Set
"""set = {1,2,3,'algobangla29','tamim iqbal',24.23}
for item in set:
    print(item)"""

# while Looping Through a Set
"""set = {1,2,3,'algobangla29','tamim iqbal',24.23}
set_list = list(set)
set_tuple = list(set)

start = 0
while start < len(set):
    print(set_tuple[start])
    start+=1"""

