# If a day is S,M,T,W,T,F,S. Further check if it is Rainy, Snowy, Sunny, Overcast, Windy.

day = input("enter the day (S,M,T,W,Th,F,Sa): ")
weather = input("Enter the weather today (Rainy, Snowy, Sunny, Overcast, Windy): ")

if day == "S":
    if weather == "Rainy":
        print("It is a Rainy Sunday")
    elif weather == "Snowy":
        print("It is a Snowy Sunday")
    elif weather == "Sunny":
        print("It is a Sunny Sunday")
    elif weather == "Overcast":
        print("It is a Overcast Sunday")
    elif weather == "Windy":
        print("It is a Windy Sunday")
    else:
        print("Invalid weather")

elif day == "M":
    if weather == "Rainy":
        print("It is a Rainy Monday")
    elif weather == "Snowy":
        print("It is a Snowy Monday")
    elif weather == "Sunny":
        print("It is a Sunny Monday")
    elif weather == "Overcast":
        print("It is a Overcast Monday")
    elif weather == "Windy":
        print("It is a Windy Monday")
    else:
        print("Invalid weather")

elif day == "T":
    if weather == "Rainy":
        print("It is a Rainy Tuesday")
    elif weather == "Snowy":
        print("It is a Snowy Tuesday")
    elif weather == "Sunny":
        print("It is a Sunny Tuesday")
    elif weather == "Overcast":
        print("It is a Overcast Tuesday")
    elif weather == "Windy":
        print("It is a Windy Tuesday")
    else:
        print("Invalid weather")

elif day == "W":
    if weather == "Rainy":
        print("It is a Rainy Wednesday")
    elif weather == "Snowy":
        print("It is a Snowy Wednesday")
    elif weather == "Sunny":
        print("It is a Sunny Wednesday")
    elif weather == "Overcast":
        print("It is a Overcast Wednesday")
    elif weather == "Windy":
        print("It is a Windy Wednesday")
    else:
        print("Invalid weather")

elif day == "Th":
    if weather == "Rainy":
        print("It is a Rainy Thursday")
    elif weather == "Snowy":
        print("It is a Snowy Thursday")
    elif weather == "Sunny":
        print("It is a Sunny Thursday")
    elif weather == "Overcast":
        print("It is a Overcast Thursday")
    elif weather == "Windy":
        print("It is a Windy Thursday")
    else:
        print("Invalid weather")

elif day == "F":
    if weather == "Rainy":
        print("It is a Rainy Friday")
    elif weather == "Snowy":
        print("It is a Snowy Friday")
    elif weather == "Sunny":
        print("It is a Sunny Friday")
    elif weather == "Overcast":
        print("It is a Overcast Friday")
    elif weather == "Windy":
        print("It is a Windy Friday")
    else:
        print("Invalid weather")

elif day == "Sa":
    if weather == "Rainy":
        print("It is a Rainy Saturday")
    elif weather == "Snowy":
        print("It is a Snowy Saturday")
    elif weather == "Sunny":
        print("It is a Sunny Saturday")
    elif weather == "Overcast":
        print("It is a Overcast Saturday")
    elif weather == "Windy":
        print("It is a Windy Saturday")
    else:
        print("Invalid weather")

else:
    print("Invalid day")