i=1
with open('countries.txt', 'r') as file:
    for line in file:
        print(str(i), line, end="")
        i+=1
print('\n')