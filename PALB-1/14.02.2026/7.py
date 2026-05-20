# to print even number 1 - n

n = int(input("Enter a number: "))

for i in range(1, n+1):
    if i % 2 == 0:
        print(i)