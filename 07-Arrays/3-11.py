def bubble(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

array1 = [5,2,1,5]
array2 = [-42, 2,4, 7,10]
array3 = [4, -6, 1, -9, 0]

print(array1)
print(bubble(array1))
print(array2)
print(bubble(array2))
print(array3)
print(bubble(array3))