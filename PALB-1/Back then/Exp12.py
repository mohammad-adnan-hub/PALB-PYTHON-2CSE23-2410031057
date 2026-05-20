# Using if-else statement, write a python program in which user have given to enter a choice of figure 2D or 3D, further there are 3 choices in each case to calculate area or volume respectively.

choice = input("Enter the choice (2D/3D): ").lower()

if choice == "2d":
    figure = input("Enter the figure (Circle, Square, Rectangle): ").lower()

    if figure == "circle":
        radius = float(input("Enter the radius of the circle: "))
        area = 3.14 * radius ** 2
        print("Area of the circle is : ", area)

    elif figure == "square":
        side = float(input("Enter the side of the square: "))
        area = side ** 2
        print("Area of the square is : ", area)

    elif figure == "rectangle":
        length = float(input("Enter the length of the rectangle: "))
        breadth = float(input("Enter the breadth of the rectangle:"))
        area = length * breadth
        print("Area of the rectangle is : ", area)

    else:
        print("Invalid figure choice")

elif choice == "3d":
    figure = input("Enter the figure (Sphere, Cube, Cuboid): ").lower()

    if figure == "sphere":
        radius = float(input("Enter the radius of the sphere: "))
        volume = (4/3) * 3.14 * radius ** 3
        print("Volume of the sphere is : ", volume)

    elif figure == "cube":
        side = float(input("Enter the side of the cube: "))
        volume = side ** 3
        print("Volume of the cube is : ", volume)

    elif figure == "cuboid":
        length = float(input("Enter the length of the cuboid: "))
        breadth = float(input("Enter the breadth of the cuboid: "))
        height = float(input("Enter the height of the cuboid: "))
        volume = length * breadth * height
        print("Volume of the cuboid is : ", volume)

    else:
        print("Invalid figure choice")

