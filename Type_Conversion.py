#Auto Conversion
a = 10
b = 20.2
sum = a+b
print("Sum : ",sum)
print(type(sum))

#Manual Conversion
a = "10"
b = 20.2
print("a : ",int(a))
sum = int(float(a)+b)
print("Sum : ",sum)
print(type(sum))