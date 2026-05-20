# sum of natural numbers from 1 - n

n = int(input("Enter a number : "))

sum = 0

for i in range(1, n+1):
    sum += i

print("The sum = ", sum)