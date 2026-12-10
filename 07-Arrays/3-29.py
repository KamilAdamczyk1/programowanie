def create_2d_arr(x,y):
    array=[]
    array+=[[0]*y]*x
    return array

for row in create_2d_arr(3,5):
    print(row)