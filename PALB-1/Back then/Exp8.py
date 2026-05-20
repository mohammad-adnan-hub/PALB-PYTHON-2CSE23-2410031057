# A company insures it's drivers in the following way :
#
# - If the driver is married
# - If the driver is unmarried, male and above 30 years of age
# - If the driver is unmarried and female and above 25 years of age
# 
# In all the other cases company insures that driver will not be insured. Marital Status, Sex, Age are recieved from user. Write a python program to check whether the driver is insured or not.

marital_status = input("Enter the marital status (Married/Unmarried): ").lower()
sex = input("Enter the sex (Male/Female):").lower()
age = int(input("Enter the age:"))

if marital_status == "married":
    print("The driver is assured")

elif marital_status == "unmarried":
    if sex == "male" and age > 30:
        print("The driver is assured")

    elif sex == "female" and age > 25:
        print("The driver is assured")

    else:
        print("The driver is not assured")

else:
    print("The driver is not assured")