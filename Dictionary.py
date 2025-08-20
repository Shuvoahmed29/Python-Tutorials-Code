"""dic = {
    'name':'shakib khan',
    'id':2001020,
    'age':29,
    'address':'Dhaka',
    'name1':'Korim Molla',
    'key1':18.36362,
    29 : 'algobangla',
    13.14:1314
}"""
# print(dic)
"""print(id(dic))

dic.popitem()

print(id(dic))"""


# Dictionary Methods
dic = {
    'name':'shakib khan',
    'id':2001020,
    'age':29,
    'address':'Dhaka'
}
#for looping through a Dictionary
# dic_key_list = list(dic.keys())
# start = 0
# end = len(dic_key_list)
# while start<end:
#     print(f'{dic_key_list[start]} : {dic[dic_key_list[start]]}')
#     start+=1

#for looping through a Dictionary
# dic_list = list(dic.keys())
# for item in dic_list:
#     print(f'{item} : {dic[item]}')


# print('Before:')
# print(dic)
# print('After:')

# - fromkeys()
# x = ('key1','key2',3,4,5,6)
# y = dict.fromkeys(x,10)
# print(y)


# - copy()
# x = dic.copy()
# x.update({'email':'xyz@gamil.com'})
# print(x)
# print(dic)


# - setdefault()
# print(dic.setdefault('email','algobangla29@gmail.com'))
# print(dic)

# - get()
# print(dic['number'])
# print(dic.get('number','Not availabale'))


# - clear()
# dic.clear()
# print(dic)

# - popitem()
# dic.popitem()
# print(dic)

#  - pop()
# dic.pop('age')
# print(dic)



# - update()
# dic.update({'name':'algobangla29','age':'1.3 year','email':'algobangla29@gmail.com'})
# print(dic)


# - items()
# print(dic.items())


"""# - values()
print('After:')
print(dic.values())"""

"""# - keys()
print('After:')
print(dic.keys())"""

