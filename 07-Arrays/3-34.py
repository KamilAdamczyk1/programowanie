def identity_matrix(n):
    matrix=[]
    for i in range(n):
        matrix.append([0]*n)
    i=0
    for row in matrix:
        row[i]=1
        i+=1
    return matrix

for row in identity_matrix(8):
    for item in row:    
        print(item, end=' ')
    print()