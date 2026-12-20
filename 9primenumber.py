prime_number = int(input("Enter a number: "))

if prime_number <= 1:
    print("The number is not a prime number")

else:
    for i in range(2, prime_number):
        if prime_number % i == 0:
            print("The number is not a prime number")
            break
    else:
        print("The number is a prime number")