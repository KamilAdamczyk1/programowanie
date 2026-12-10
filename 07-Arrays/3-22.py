import random
def rand_elem(array):
    return array[random.randint(0,len(array)-1)]

arr=[1,2,3,4,5,6,7,8,9]
print(rand_elem(arr))
print(rand_elem(arr))
print(rand_elem(arr))
print(rand_elem(arr))
print(rand_elem(arr))