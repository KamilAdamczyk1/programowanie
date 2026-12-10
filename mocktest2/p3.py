def f(array2D):
    for i in range(len(array2D)):
        suma_w = 0
        suma_k = 0
        for j in range(len(array2D)):
            suma_w+=array2D[i][j]
            suma_k+=array2D[j][i]
    if suma_w != suma_k:
        return False
    else:
        return True

array=[
    [3,7,2],
    [4,2,5],
    [5,2,1]
]
array1=[
    [3,7,2],
    [4,2,5],
    [9,2,1]
]

print(f(array))
print(f(array1))




