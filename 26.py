x = int(input("Enter x coordinate: "))
y = int(input("Enter y coordinate: "))

if x == 0 and y == 0:
    print("Point lies at the Origin")
elif x == 0:
    print("Point lies on the Y-axis")
elif y == 0:
    print("Point lies on the X-axis")
else:
    print("Point lies neither on axis nor at the origin")
