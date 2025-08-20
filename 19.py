num = int(input("Enter a five-digit number: "))
rev = 0
temp = num

while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10

print("Reversed number =", rev)

if num == rev:
    print("Equal (Palindrome)")
else:
    print("Not Equal")
