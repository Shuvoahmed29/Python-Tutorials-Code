try:
    a = 10
    b = 20
    ans = a/b
    print(ans)
    raise KeyError
except:
    print("Hello Error")