# If there is a circle with centre at (x,y) and radius r, write a program to check whether a point (a,b) lies inside the circle, on the circle or outside the circle.

# d**2=(a-x)**2+(b-y)**2

# if d**2 < r**2, then point lies inside the circle.

# if d**2 = r**2, then point lies on the circle.

# if d**2 > r**2, then point lies outside the circle.

x = float(input("Enter the x-coordinate of the center of the circle: "))
y = float(input("Enter the y-coordinate of the center of the circle: "))   
r = float(input("Enter the radius of the circle: "))
a = float(input("Enter the x-coordinate of the point: "))
b = float(input("Enter the y-coordinate of the point: "))

d_sq = (a - x)**2 + (b - y)**2
r_sq = r**2

if d_sq < r_sq:
    print("The point lies inside the circle.")

elif d_sq == r_sq:
    print("The point lies on the circle.")

else:
    print("The point lies outside the circle.")