# Write a program in python to take digit as an input from the user from 0 - 9 and prints it in words. And if the number is not from 0-9 then it should print that number is invalid.

num = int(input("Enter a number between 0 -9 : "))

for i in range(0,9):
    if i == num:
        