def f(a,b,c):
    if (a>b and a<c) or (a>c and a<b):
        return a
    elif (b>a and b<c) or (b>c and b<a):
        return b
    elif (c>a and c<b) or (c>b and c<a):
        return c

print(f(8,3,5))
print(f(3,4,5))
print(f(2,5,3))