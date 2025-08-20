l = int(input("Enter length of rectangle: "))
b = int(input("Enter breadth of rectangle: "))

area = l * b
perimeter = 2 * (l + b)

if area > perimeter:
    print("Area is greater than Perimeter")
elif area < perimeter:
    print("Perimeter is greater than Area")
else:
    print("Area and Perimeter are equal")
