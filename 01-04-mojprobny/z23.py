def f(n):
    result1 = f'{n} x 1 = {n*1}\n'  
    result2 = f'{n} x 2 = {n*2}\n'  
    result3 = f'{n} x 3 = {n*3}\n'  
    result4 = f'{n} x 4 = {n*4}\n'  
    result5 = f'{n} x 5 = {n*5}\n'  
    result6 = f'{n} x 6 = {n*6}\n'  
    result7 = f'{n} x 7 = {n*7}\n'  
    result8 = f'{n} x 8 = {n*8}\n'  
    result9 = f'{n} x 9 = {n*9}\n'  
    result10 = f'{n} x 10 = {n*10}\n'

    return result1+result2+result3+result4+result5+result6+result7+result8+result9+result10

# print(f(6))

def g(n):
    result=''
    for i in range(1,11):
        result += f'{n} x {i} = {n*i}\n'
    return result

print(g(6))