arr=[-15,8,-31,47,-2,19]

def sort(array):
    n=len(array)
    for i in range(n):
        for j in range(n-i-1):
            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
    return array

arr2=sort(arr)
print(arr2[0], arr2[-1])