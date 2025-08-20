num = int(input("Enter a four-digit number: "))

first = num // 1000
last = num % 10
s = first + last

print("Sum of first and last digit =", s)
