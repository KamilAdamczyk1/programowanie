def f(n):
    result=0
    number1=0
    number2=1
    for i in range(0,n-2):
        result = number1+number2
        number1=number2
        number2=result
    return result

print(f(9))