import math

x = int(input("Enter x-coordinate of circle center: "))
y = int(input("Enter y-coordinate of circle center: "))
r = int(input("Enter radius of circle: "))

px = int(input("Enter x-coordinate of point: "))
py = int(input("Enter y-coordinate of point: "))

dist = math.sqrt(pow(px - x, 2) + pow(py - y, 2))

if dist < r:
    print("Point lies inside the circle")
elif dist == r:
    print("Point lies on the circle")
else:
    print("Point lies outside the circle")
