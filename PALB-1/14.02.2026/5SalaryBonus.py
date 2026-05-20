# Write a python program for employee bonus calculation according to the following conditions :-

# - If employee has completed 5 years of service --> 10% Bonus & the salary is less than 50000 --> +5% Bonus

year = int(input("Enter the number of years of service: "))

salary = int(input("Enter the salary: "))

bonus = 0

if year >= 5:
    bonus = salary * 0.1
    if salary < 50000:
        bonus += salary * 0.05
    print("The employee bonus is : ", bonus)
    print("Total salary = ", salary + bonus)
else:
    print("The employee is not eligible for bonus.")