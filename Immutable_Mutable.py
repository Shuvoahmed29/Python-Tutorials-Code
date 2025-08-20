# Integers
# a = 10
# print(id(a))
# a = 8
# print(id(a))

# Floating-point numbers
# a = 10.23
# print(id(a))
# a = 10.22
# print(id(a))

# Strings
# a = "Hello"
# print(id(a))
# a = "Wello"
# print(id(a))

# Tuples
# a = (1,2,3)
# print(id(a))
# a = (1,2,4)
# print(id(a))

# Frozen Sets
# a = frozenset([1,2,3,4])
# print(id(a))
# a = frozenset([1,2,3,4])
# print(id(a))

# Booleans
# a = False
# print(id(a))
# a = True
# print(id(a))

# Mutable Data Types

# Lists
# a = [1,2,3]
# print(a)
# print(id(a))
# a[2] = 4
# print(a)
# print(id(a))

# Dictionaries
# a = {'a':2,'b':20,'c':50}
# print(a)
# print(id(a))
# a['b']=17
# print(a)
# print(id(a))


# Sets
# a = {1,2,3,4,1}
# print(a)
# print(id(a))
# a.add(5)
# print(a)
# print(id(a))


# Byte Arrays
a = bytearray(b"Hello World!")
print(a)
print(id(a))
a.extend(b" Python")
print(a)
print(id(a))