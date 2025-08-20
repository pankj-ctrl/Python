num = input("Enter a five-digit number: ")

new_num = ""
for d in num:
    new_num += str((int(d) + 1) % 10)

print("New number =", new_num)
