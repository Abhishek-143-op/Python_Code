#function to Check if no. prime or not 


def is_prime(n): #not efficient for big numbers. 
    
    if n <1:
        return False 
    
    for i in range (2,n):
        if n%i == 0 :
            return False     
    else:
        return True 
        
num1=int(input("Enter the number to check if it is prime or not : "))
if is_prime(num1):
    print(f"The number {num1} is prime. ")
else:
    print(f"The number {num1} is not prime ")
    
    
    
    
    
def efficient_is_prime(n):
    if n <= 1:
        return False  # Numbers <= 1 are not prime

    # Check for factors from 2 up to sqrt(n)
    # A number is prime if it has no divisors other than 1 and itself
    for i in range(2, int(n**0.5) + 1):
        # If n is divisible by i, it is not prime
        if n % i == 0:
            return False  # Found a divisor, so not prime
    # No divisors found, number is prime
    return True

# Input from the user
num = int(input("Enter a number to check if it is prime: "))

# Call the function and print the result
if efficient_is_prime(num):
    print(f"{num} is a prime number by efficient code .")
else:
    print(f"{num} is not a prime number by efficient code .")

    
    
    