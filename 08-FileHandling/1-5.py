with open('countries.txt', 'r') as file:
    a=1
    for i in file:
        print(f'{a}. {i}', end='')
        a+=1