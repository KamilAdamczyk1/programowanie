def to1d(arr):
    oned=[]
    for row in arr:
        for item in row:
            oned.append(item)
    return oned

def to2d(arr,x,y):
    twod=[]
    i=0
    for i in range(x):
        row=[]
        for j in range(y):
            row.append(arr[i])
            i+=1
        twod.append(row)
    return twod
arr1=[
    [2,3],
    [1,5]
]

arr2=[
    [5,0,3,7,5],
    [9,0,9,1,2]
]

arr3=[
    [2,1],
    [3,5],
    [7,4],
    [2,6]
]

arr4=[2,3,1,5]

arr5=[5,0,3,7,5,9,0,9,1,2]

arr6=[2,1,3,5,7,4,2,6]

print(to1d(arr1))
print(to1d(arr2))
print(to1d(arr3))

print('--------------------')
for row in to2d(arr4,2,2):
    for item in row:
        print(item, end=' ')
    print()
print('--------------------')
for row in to2d(arr5,2,5):
    for item in row:
        print(item, end=' ')
    print()
print('--------------------')
for row in to2d(arr6,4,2):
    for item in row:
        print(item, end=' ')
    print()