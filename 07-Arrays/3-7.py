arr = ['Genowefa', 'Onufry', 'Celestyna', 'Alojzy', 'Pankracy']

x=''
for i in arr:
    x+=i+', '
print('Names: '+x)
print('Longest name: '+max(arr, key=len))
