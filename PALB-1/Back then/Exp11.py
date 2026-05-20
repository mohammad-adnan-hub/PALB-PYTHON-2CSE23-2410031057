# Write a program to calculate student division based on percentage obtained in a subject. The grading criteria are as follows:
# 
# - Percentage above 60 : Division 1st
# - Percentage 59 to 50 : Division 2nd
# - Percentage 49 to 40 : Division 3rd
# - Percentage below 40 : Division Fail
#
# Using Match-Case statement

percentage = float(input("Enter the percentage: "))

match percentage:
    case p if p > 60:
        print("Division 1st")
    case p if 59 >= p >= 50:
        print("Division 2nd")
    case p if 49 >= p >= 40:
        print("Division 3rd")
    case _:
        print("Division Fail")