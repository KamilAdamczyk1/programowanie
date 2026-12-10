price_list = {
'T-shirt': 19.99,
'Jeans': 49.99,
'Jacket': 89.99,
'Sneakers': 59.99,
'Hat': 15.99
}
total_bf = 0
print('Prices before the discount: ')
for product, price in price_list.items():
    print(f'{product}: {price}')
    total_bf+=price
print('\nTotal value of products before the discount: ', round(total_bf,2))

total_af=0
print('\n\nPrices after the discount: ')
for product, price in price_list.items():
    price*=0.9
    price=round(price,2)
    print(f'{product}: {price}')
    total_af+=price
print('\nTotal value of products after the discount: ', round(total_af,2))