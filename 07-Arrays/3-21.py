arr=[1,2,3,4,5,6,7,8,9]
arr1=[1,2,3,4,5]
arr4=[1,2,20,3]
arr5=[1,1,1,1,1,1,1,1,1]
check=True
for i in arr1:
    if i not in arr:
        check=False

print(check)

