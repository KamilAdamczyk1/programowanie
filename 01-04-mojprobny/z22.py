def f(n):
    sum=0
    for i in range(0,n+1):
        if i%2==0:
            sum+=i

    return sum

print(f(10))
print(f(0))
print(f(5))
print(f(8))