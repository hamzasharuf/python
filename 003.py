# Variable naming تسمية المتغيرات

# Print in single line
x = "Ahmed"
print('Hello Python')
print('Hello', 'Python')
print(f'Hello {x} How are you')
print('Hello', x, "How are you")

# Print in multilines الطباعة فى عدة اسطر
# Half Pyramid نصف الهرم
'''
*
**
***
****
*****
'''

# Full pyramid الهرم الكامل
'''
    *
   ***
  *****
 *******
*********
'''

# String concatination دمج النصوص

first_name = "Hamza"
last_name = "Sharaf"
full_name = first_name + ' ' + last_name
print(full_name)


# Take input from user استقبال مدخلات من المستخدم
title = input('Enter the title : ')
print(title)

# Homework (receipt printing) الواجب : طباعة الفاتورة
'''
Enter the name of the first item : Coffee
Enter the name of the second item : Cake

========================
      CASH RECEIPT
========================
Item 1: Coffee .... $5.5
Item 2: Cake ...... $3.2
------------------------
Total: $8.7
========================
'''