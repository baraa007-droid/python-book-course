# Chapter 6 - prime numbers with functions (6.7)
def isPrime(number):
    divisor = 2
    while divisor <= number / 2:
        if number % divisor == 0:
            return False
        divisor += 1
    return True

def printPrimeNumbers(numberOfPrimes):
    count = 0
    number = 2
    while count < numberOfPrimes:
        if isPrime(number):
            count += 1
            print(number, end=" ")
            if count % 10 == 0:
                print()
        number += 1

print("The first 50 prime numbers are")
printPrimeNumbers(50)
