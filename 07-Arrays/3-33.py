arr=[
    [1,2,3,4,5],
    [6,7,8,9,1],
    [4,1,2,3,2],
]


for row in arr:
    row[0], row[-1] = row[-1], row[0]

for row in arr:
    print(row)