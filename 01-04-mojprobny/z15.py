def f(a,b,operator):
    if operator=='+':
        return a+b
    elif operator=='-':
        return a-b
    elif operator=='*':
        return a*b
    elif operator=='/':
        return a/b

print(f(2,3,'+'))
print(f(2,3,'-'))
print(f(2,3,'*'))
print(f(2,3,'/'))