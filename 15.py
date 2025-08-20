amt = int(input("Enter amount to withdraw (in hundreds): "))

hundreds = amt // 100
fifties = amt // 50
tens = amt // 10

print("100 Notes =", hundreds)
print("50 Notes  =", fifties)
print("10 Notes  =", tens)
