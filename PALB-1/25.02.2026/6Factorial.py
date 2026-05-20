# Write a function in python to print the factorial of a given number using iterator

def factorial(num):
    result = 1
    for i in range(1,num):
        result *= i
    print(result)

num = factorial(5)