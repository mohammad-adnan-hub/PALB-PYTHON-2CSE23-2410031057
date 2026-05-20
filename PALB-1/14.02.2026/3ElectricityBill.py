#Write a program in python to check electricity bill calculation.

unit = int(input("Enter the number of units consumed: "))

if unit <= 100:
    bill = unit * 3
elif unit <= 200:
    bill = 100 * 3 + (unit - 100) * 5
else:
    bill = 100 * 3 + 100 * 5 + (unit - 200) * 7

print("The electricity bill is : ", bill) 