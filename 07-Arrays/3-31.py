arr=[
    [1,19],
    [5,40],
    [-7,11],
    [29,-38]
]
min_check=[]
max_check=[]
for row in arr:
    min_check.append(min(row))
    max_check.append(max(row))

for i in range(4):
    for j in range(2):
        checking=arr[i][j]
        if checking==min(min_check):
            x=i
            y=j
        if checking==max(max_check):
            k=i
            l=j


print(f'Min is: {min(min_check)}, and is located at {x+1} row and {y+1} column.')
print(f'Max is: {max(max_check)}, and is located at {k+1} row and {l+1} column') 