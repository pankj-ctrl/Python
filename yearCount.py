year= int(input("Enter Year: "))
days=0

for y in range(1900,year):
    if((y%4==0 and y%100!=0)or(y%400==0)):
        days=days+366
    else:
       days=days+365
print(days)
rem=(days+1)%7
match rem:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 0:
        print("Sunday")