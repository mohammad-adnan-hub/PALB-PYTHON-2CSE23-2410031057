# Write a function to chech if the given string is palindrome or not

def check_palindrome(str):
    newstr = str[::-1]
    if (newstr == str):
        print("Is Palindrome")
    else:
        print("Is not a palindrome")

s = input("Enter a string : ")

check_palindrome(s)