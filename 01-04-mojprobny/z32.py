def f(n):
    result=''
    for i in range(1,n+1):
        if n%i==0:
            result+=str(i)+' '
    if result==f'1 {n} ':
        return True
    else:
        return False
print(f(13))