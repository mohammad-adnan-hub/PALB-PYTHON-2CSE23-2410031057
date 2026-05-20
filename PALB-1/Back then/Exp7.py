# There are 3 boys Ram, Shyam and Ajay. Their ages are input by user. Write a python program to find the youngest among them :-

ram = int(input("Enter the age of Ram : "))
shyam = int(input("Enter the age of Shyam : "))
ajay = int(input("Enter the age of Ajay : "))

if (ram < shyam) and (ram < ajay):
    print("Ram is the youngest")

elif (shyam < ram) and (shyam < ajay):
    print("Shyam is the youngest")

else:
    print("Ajay is the youngest")
    
