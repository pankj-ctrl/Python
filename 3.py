l=[]
def isPrime(num):
    
    for i in range(2,int(num/2+1)):
        if(num%i==0):
           break
    else:
        l.append(num)
        


num=int(input("Enter a number range : "))

for i in range(2,num):
       isPrime(i)

print(l) 