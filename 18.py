year = int(input("Enter a year: "))

days = 0
for y in range(1900, year):
    if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):
        days += 2
    else:
        days += 1

day = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
print("On 1st January", year, "it was", day[days % 7])
