arr=[1,2,3,4,5,6,7,8,9,10]
given=int(input('Enter a number to check: '))
total=0
for i in range(len(arr)):
    if given<arr[i]:
        total+=1
print('Total numbers greater than', given, 'in array is: ',total)