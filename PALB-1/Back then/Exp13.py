# Write a python program to find SI and CI in which P, R, T are given by users. THen find it's difference.
# If the difference lies beween 0-50 --> Find it's square
# If the differnce lies between 51-200 --> Fint it's cube 
# If the differnce lies between 200-2000 --> Find it's square root
# If ther difference is above 2000 --> Find it's cube root
#
# SI = (P * R * T) / 100
# CI = P * ( (1 + R/100) ** T ) - P
#
# (Without using math module)

P = float(input("Enter the principle amount: "))
R = float(input("Enter the rate of interest: "))
T = float(input("Enter the time in years: "))

SI = (P * R * T) / 100
CI = P * ( (1 + R/100) ** T )