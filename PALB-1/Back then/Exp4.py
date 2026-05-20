# While purchasing certain items at certain price, the 10% discount is offered by the shopkeeper if purchasing item is greater than Rs. 1000. Quantity and Price are the user inputs. Write a python program to calculate total expenses :-

quantity = int(input("Enter the quantity of item : "))

price = float(input("Enter the price of item : "))

if (quantity > 1000):
    total_expense = (quantity * price) - (0.1 * quantity * price)

else:
    total_expense = quantity * price

print("Total expense is :Rs.", total_expense)