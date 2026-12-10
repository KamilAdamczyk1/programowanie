temperatures = [
 3, 7, 1, -2, 6, -4, 5, 1, 2, 3,
 4, -1, 0, 2, -1, -2, 5, -2, 7, 2,
 -1, 4, 1, -4, 2, 3, 6, 7, 5, 7
]

print('Month: March')
print('Number of measurements: ', len(temperatures))
sum=0
negative=0
for i in temperatures:
    sum+=i
    average = round(sum/len(temperatures),2)
    if i < 0:
        negative+=1
print('Average temperature in the month: ', average)
print('Minimum temperature: ', min(temperatures))
print('Maximum temperature: ', max(temperatures))
print('Number of days with negative temperature: ', negative)