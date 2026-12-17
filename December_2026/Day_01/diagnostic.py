#----------------------------------------------------------------------------------------------
#----------------------------------------EXCERCISE A-------------------------------------------
#----------------------------------------------------------------------------------------------

transactions = [
    {"product": "Laptop", "price": 1200, "quantity": 2},
    {"product": "Mouse", "price": 25, "quantity": 10},
    {"product": "Keyboard", "price": 75, "quantity": 5},
    {"product": "Monitor", "price": 300, "quantity": 3},
    {"product": "Laptop", "price": 1200, "quantity": 1},
]

def sortCriteria(l):
    return l['revenue']

total_rev = 0
total_transactions = 0

for transaction in transactions:
    total_rev += transaction['price'] * transaction['quantity']
    total_transactions += transaction['quantity']
    transaction['revenue'] = transaction['price'] * transaction['quantity']

avg_rev = total_rev / len(transactions)

transactions.sort(key=sortCriteria)

max_product_rev = transactions[-1]['product']

product_names_sorted = []
for transaction in transactions:
    product_names_sorted.append(transaction['product'])


avg_transaction_value = total_rev / total_transactions

print(total_rev)
print(avg_rev)
print(max_product_rev)
print(product_names_sorted)
print(avg_transaction_value)
print("-------------------------------------------------------------------------------")

#----------------------------------------------------------------------------------------------
#----------------------------------------EXCERCISE B-------------------------------------------
#----------------------------------------------------------------------------------------------

#[1, 2, 3, 4]
#[1, 2, 3, 4]
#--------------
#[1, 2, 3]

#----------------------------------------------------------------------------------------------
#----------------------------------------EXCERCISE C-------------------------------------------
#----------------------------------------------------------------------------------------------

import numpy as np

arr = np.arange(1, 21)
print(arr)

reshaped_arr = arr.reshape(4, 5)
print(reshaped_arr)

for x in reshaped_arr:
    print(x.mean())

filtered_arr = reshaped_arr[reshaped_arr > 10]
print(filtered_arr)

scaled_arr = filtered_arr * 3
print(scaled_arr)
print("-------------------------------------------------------------------------------")

#----------------------------------------------------------------------------------------------
#----------------------------------------EXCERCISE D-------------------------------------------
#----------------------------------------------------------------------------------------------

import pandas as pd

data = [
    {"employee": "John", "age": 24, "salary": 1200},
    {"employee": "Maria", "age": 19, "salary": 800},
    {"employee": "Helen", "age": 37, "salary": 2400},
    {"employee": "Bob", "age": 30, "salary": 1800},
    {"employee": "Arthur", "age": 52, "salary": 5000}
]

df = pd.DataFrame(data)

avg_salary = df['salary'].mean()
print(avg_salary)

filtered_df = df.loc[df['salary'] > 2000]
print(filtered_df)

max_salary_employee = df.loc[df['salary'] == df['salary'].max()]['employee']
print(max_salary_employee)

#----------------------------------------------------------------------------------------------
#----------------------------------------EXCERCISE E-------------------------------------------
#----------------------------------------------------------------------------------------------

#Query 1:
'''
SELECT * FROM employees
'''

#Query 2:
'''
SELECT * FROM employees WHERE salary > 2000
'''

#I don't know 3, 4, 5