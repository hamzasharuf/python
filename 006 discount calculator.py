realPrice = 50
age = int(input('Enter your age : '))
discountPercent = 0

if age >= 65:
    discountPercent = 100
elif age <= 10:
    discountPercent = 100
elif age < 25:
    discountPercent = 50
else:
    discountPercent = 0

price = realPrice - (realPrice * discountPercent / 100)

print(f'The final price is {price}')
