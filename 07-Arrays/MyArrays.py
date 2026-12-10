def secondlargest(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr[-2]


def difference(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr[-1] - arr[0]

def median(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    if len(arr)%2!=0:
        middle=((len(arr))//2)
        return arr[middle]
    elif len(arr)%2==0:
        middle1_i=((len(arr))//2)
        middle2_i=((len(arr))//2)-1
        middle1=arr[middle1_i]
        middle2=arr[middle2_i]
        mediana=(middle1+middle2)/2
        return mediana

def two_element(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return f'{arr[0]},{arr[-1]}'

def array_as_string(arr):
    string=''
    for i in range(len(arr)):
        string+=str(arr[i])
        if i < len(arr) - 1:
            string+='-'
    return string