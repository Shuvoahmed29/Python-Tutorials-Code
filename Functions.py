# - Creating a Function
# def addition():
#     a = 100
#     b = 20
#     print(a+b)

# - Calling a Function
# addition()

# - Parameters
# def addition(a,b):
#     print(a+b)

# Arguments
# addition(10,5)
# addition(101,15)
# addition(10,15)
# addition(10,25)
# addition(120,5)
# addition(10,45)


#- Required Parameters(no. Parameters= no. Arguments)
# def mul(x,y):
#     print(x*y)

# mul(2)


# - Default Parameters
# def mul(x,y=1):
#     print(x*y)

# mul(2)
# mul(10,3)


# Arbitrary Arguments/Variable Length Arguments(Tuple)
# def add(*values):
#     print(values)
    # sum = 0
    # for number in values:
    #     sum += number
    # print(sum)

# add(1,2,3,'a','Korim uddin',29.29,11.11)
# add(10,20,30)
# add(1,2,3,4,5,6,76,8,98)
# add(12,2)


# - Keyword Arguments(Dictionary)
# def keyword(**info):
#     print(info)
#     print(info.keys())
#     print(info.values())


# keyword(
#     name = 'Korim Molla',
#     age = 29,
#     adress = 'Dhaka'
# )


# - Function Return 
# - Single Value Return
# def add(x,y):
#     sum = x+y
#     return sum

# restult = add(10,13)
# print(restult)

# - Multiple Value Return(Tuple)
# def math(x,y):
#     return x+y,x-y,x*y,x/y

# restult = math(10,13)
# print(restult)
# print(type(restult))

# - Return Nothing
# def add(x,y):
#     print(x+y)

# add(10,13)

# - Return List
# def math(x,y):
#     return [x+y,x-y,x*y,x/y]

# restult = math(10,13)
# print(restult)
# print(type(restult))

# - Return Set
# def math(x,y):
#     return {x+y,x-y,x*y,x/y}

# restult = math(10,13)
# print(restult)
# print(type(restult))

#  - Return Dictionary
# def math(x,y):
#     return {'Sum':x+y,'sub':x-y,'mul':x*y,'div':x/y}

# restult = math(10,13)
# print(restult)
# print(type(restult))


# - Return for early exist
# def new(x):
#     if x>18:
#         return True
#     else:
#         return False

# result = new(27)
# print(result)


# - Pass Statement
# def new1(x,y,z):
#     pass


# print("Hello")


# - Local Variable
# def new():
#     x = 100
#     y = 200
#     print(x+y)

# new()
# print(x+y)->Error

# - Global Variable
# a = 10
# b = 20
# def new():
#     print(a+b)

# new()
# print(a+b)

# - Change Global Variable inside the Function
# a = 10
# b = 20
# def new():
#     global a
#     a = 200
#     print("This is Local Variable: ",a+b)

# new()
# print("This is Global Variable: ",a+b)


# Lambda Function
# result = lambda: 10+20
# print(result())

# result = lambda x,y: x*y 
# print(result(10,201))

# What-> Why->what
# result = lambda x,y: x if x>y else y
# print(result(1000,201))

# What-> Why->what
# result = lambda x,y,z: x if(x>y and x>z) else(y if y>z else z)
# print(result(1000,200,30))