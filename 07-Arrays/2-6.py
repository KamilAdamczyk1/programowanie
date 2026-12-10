matrix = [
    [0,0,0],
    [0,0,0],
    [0,0,0]
]
i=0
for row in matrix:
   matrix[i][i] = 1
   i+=1

for row in matrix:
   for item in row:
      print(item, end=' ')
   print() 
