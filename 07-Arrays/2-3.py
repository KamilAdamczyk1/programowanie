# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
food_expanses = 0
transport_expanses = 0
utilities_expanses = 0
total=0
weekly_expenses = []
for row in monthly_expenses:
    food_expanses+=row[0]
    transport_expanses+=row[1]
    utilities_expanses+=row[2]
    total += row[0]+row[1]+row[2]
    weekly_expenses.append(sum(row))


# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:',food_expanses)
print('Transport:',transport_expanses)
print('Utilities:',utilities_expanses)
print('Week 1:',weekly_expenses[0])
print('Week 2:',weekly_expenses[1])
print('Week 3:',weekly_expenses[2])
print('Week 4:',weekly_expenses[3])
print('---------------')
print('TOTAL:',total)
