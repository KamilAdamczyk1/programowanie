def transpose_matrix(m):
    transposed=[]
    rows=len(m)
    cols=len(m[0])
    for row in range(cols):
        transposed.append([0]*rows)

    for i in range(rows):
        for j in range(cols):
            transposed[j][i]=m[i][j]
    return transposed

arr1=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

arr2=[
    [1,2,3,4,5],
    [6,7,8,9,0]
]

arr3=[
    [5,6,7,8]
]

print('---------------------')
for row in transpose_matrix(arr1):
    for item in row:
        print(item, end=' ')
    print()
print('---------------------')
for row in transpose_matrix(arr2):
    for item in row:
        print(item, end=' ')
    print()
print('---------------------')
for row in transpose_matrix(arr3):
    for item in row:
        print(item, end=' ')
    print()
print('---------------------')

