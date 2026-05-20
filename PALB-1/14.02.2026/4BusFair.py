# Write a python program to check bus fair according to the conditions :-

# - If age is less than 5 --> No Fair
# - If age is between 5 - 12 --> Half Fair
# - If age is between 13 - 60 --> Full Fair
# - If age is above 60 --> 30% Discount on Fair

fair = int(input("Enter the bus fair: "))
age = int(input("Enter your age: "))

if age < 5:
    fair = 0
    print("No Fair. fair = ", fair)

elif age <= 12:
    fair = fair / 2
    print("Half Fair, Fair = ", fair)

elif age <= 60:
    print("Full Fair, Fair = ", fair)

else:
    fair = fair * 0.7
    print("30% Discount on Fair, Fair = ", fair)
