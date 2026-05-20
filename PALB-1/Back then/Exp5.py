# Write a program to calculate student division based on percentage obtained in a subject. The grading criteria are as follows:
# 
# - Percentage above 60 : Division 1st
# - Percentage 59 to 50 : Division 2nd
# - Percentage 49 to 40 : Division 3rd
# - Percentage below 40 : Division Fail

percentage = float(input("Enter the percentage obtained: "))

if percentage > 60:
    print("Division 1st")

elif 50 <= percentage <= 59:
    print("Division 2nd")

elif 40 <= percentage <= 49:
    print("Division 3rd")

else:
    print("Division Fail")