#If a day is S,M,T,W,T,F,S. Further check if it is Rainy, Snowy, Sunny, Overcast, Windy.
#Using Match-Case statement

day = input("enter the day (S,M,T,W,Th,F,Sa): ")
weather = input("Enter the weather today (Rainy, Snowy, Sunny, Overcast, Windy): ")

match day:
    case "S":
        match weather:
            case "Rainy":
                print("It is a Rainy Sunday")
            case "Snowy":
                print("It is a Snowy sunday")
            case "Sunny":
                print("It is a Sunny sunday")
            case "Overcast":
                print("It is a Overcast sunday")
            case "Windy":
                print("It is a Windy sunday")
            case _:
                print("Invalid weather")

    case "M":
        match weather:
            case "Rainy":
                print("It is a Rainy Monday")
            case "Snowy":
                print("It is a Snowy Monday")
            case "Sunny":
                print("It is a Sunny Monday")
            case "Overcast":
                print("It is a Overcast Monday")
            case "Windy":
                print("It is a Windy Monday")
            case _:
                print("Invalid weather")
    
    case "T":
        match weather:
            case "Rainy":
                print("It is a Rainy Tuesday")
            case "Snowy":
                print("It is a Snowy Tuesday")
            case "Sunny":
                print("It is a Sunny Tuesday")
            case "Overcast":
                print("It is a Overcast Tuesday")
            case "Windy":
                print("It is a Windy Tuesday")
            case _:
                print("Invalid weather")

    case "W":
        match weather:
            case "Rainy":
                print("It is a Rainy Wednesday")
            case "Snowy":
                print("It is a Snowy Wednesday")
            case "Sunny":
                print("It is a Sunny Wednesday")
            case "Overcast":
                print("It is a Overcast Wednesday")
            case "Windy":
                print("It is a Windy Wednesday")
            case _:
                print("Invalid weather")

    case "Th":
        match weather:
            case "Rainy":
                print("It is a Rainy Thurday")
            case "Snowy":
                print("It is a Snowy Thurday")
            case "Sunny":
                print("It is a Sunny Thurday")
            case "Overcast":
                print("It is a Overcast Thurday")
            case "Windy":
                print("It is a Windy Thurday")
            case _:
                print("Invalid weather")

    case "F":
        match weather:
            case "Rainy":
                print("It is a Rainy Friday")
            case "Snowy":
                print("It is a Snowy Friday")
            case "Sunny":
                print("It is a Sunny Friday")
            case "Overcast":
                print("It is a Overcast Friday")
            case "Windy":
                print("It is a Windy Friday")
            case _:
                print("Invalid weather")

    case "Sa":
        match weather:
            case "Rainy":
                print("It is a Rainy Saturday")
            case "Snowy":
                print("It is a Snowy Saturday")
            case "Sunny":
                print("It is a Sunny Saturday")
            case "Overcast":
                print("It is a Overcast Saturday")
            case "Windy":
                print("It is a Windy Saturday")
            case _:
                print("Invalid weather")
    case _:
        print("Invalid day")