# Write a function to count vowels in a string

def vowel_count(str):
    str.lower()
    count = 0
    for i in str:
        if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u':
            count += 1
    print(count) 

s = input("Enter a string : ")

cnt = vowel_count(s)