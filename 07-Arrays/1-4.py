arr = [2,3,7,5,4]

print(arr)
print('Number of elements', len(arr))
print('First', arr[0])
print('Second',arr[1])
print('Last',arr[-1])
print('Last without -',arr[4])
print('Sum of first and last',arr[0] + arr[-1])
print('middle',arr[2])
result=''
for i in arr:
    result+=str(i)+' '
print('Every value separated', result)

# for i in arr:
#     result+=i

# print(i)