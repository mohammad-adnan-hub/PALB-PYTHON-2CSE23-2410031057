# Write a program in python to find the total number of times letter p is appeared in the string.

# peter piper picked a piece of picked paper

str = "peter piper picked a piece of picked paper"

count = 0

for i in str:
    if i == 'p':
        count += 1

print(count)