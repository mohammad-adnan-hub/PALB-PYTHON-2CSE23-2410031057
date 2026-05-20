# Write a function to print the second largest element of a list

l = [22,11,33,44,55]

def second_largest(l):
    l = list(set(l))
    l.sort()
    print(l[-2])

second_largest(l)