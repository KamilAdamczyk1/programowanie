products = {
'Laptop': 15,
'Desktop PC': 10,
'Monitor': 25,
'Keyboard': 50,
'Mouse': 60,
'External Hard Drive': 30,
'Printer': 12,
'Router': 20,
'USB Flash Drive': 100,
'Graphics Card': 8
}
sum_of_products = 0
for product, count in products.items():
    print(f'{product}: {count}')
    sum_of_products+=count
print('Total number of products: ', sum_of_products)