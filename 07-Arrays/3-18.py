import MyArrays

array=[7,3,8,5,2,12]

print(*array, sep=',')
print('Sorted:', sorted(array))
print('Second largest number:', MyArrays.secondlargest(array))
print('Difference between largest and lowest number:', MyArrays.difference(array))
print('Median:', MyArrays.median(array))
print('Smallest and largest number:', MyArrays.two_element(array))
print('Numbers as a string:', MyArrays.array_as_string(array))