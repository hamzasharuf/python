# User Inputs
item1_name = input("Enter first item name : ")
item1_price = input("Enter first item price : ")
item2_name = input("Enter second item name : ")
item2_price = input("Enter second item price : ")

# Calculate Total حساب المجموع
total = float(item1_price) + float(item2_price)

# Print the receipt
print('========================')
print('      CASH RECEIPT')
print('========================')
print(f'Item 1: {item1_name} ....${item1_price}')
print(f'Item 2: {item2_name} ......${item2_price}')
print('------------------------')
print(f'Total: ${total}')
print('========================')
