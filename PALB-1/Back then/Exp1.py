# You are given 5 integer inputs that are the a, b, c, d, e and write a python program to calculate this expression of result:-
# a + b * c << d & e or a ** 2
# where a = 2, b = 3, c = 4, d = 1, e = 8

a = int(input("Enter the value of a : "))
b = int(input("Enter the value of b : "))
c = int(input("Enter the value of c : "))
d = int(input("Enter the value of d : "))
e = int(input("Enter the value of e : "))

result = a + b * c << d & e or a ** 2

print(result)