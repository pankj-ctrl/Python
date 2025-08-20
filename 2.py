def isPrime(num):
    
    for i in range(2,int(num/2+1)):
        if(num%i==0):
            print(" n is not prime number")
            break
    else:
        print(" n is prime number")


num=int(input("Enter a number "))
isPrime(num)

