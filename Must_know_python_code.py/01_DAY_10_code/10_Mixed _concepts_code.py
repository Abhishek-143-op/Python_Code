
import random
# Function 1: Sum of N numbers
def sum_of_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    print(f"The sum of first {n} numbers is: {total}\n")

# Function 2: Reversing a number
def reverse_number(n):
    rev = 0
    temp = n
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n //= 10
    print(f"The reverse of {temp} is: {rev}\n")
    return rev

# Function 3: Reversing a string
def reverse_string(s):
    rev = s[::-1]  # slicing trick for reversing
    print(f"The reverse of '{s}' is: '{rev}'\n")
    return rev

# Function 4: Factorial using recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Function 5: Number Guessing Game
def guessing_game():
    secret_num = random.randint(1, 10)
    guess = int(input("Guess a number between 1 and 10: "))
    if guess == secret_num:
        print("🎉 Correct Guess! You win!\n")
    else:
        print(f"❌ Wrong guess. The correct number was {secret_num}\n")

# Function 6: Check if a number is Palindrome
def is_palindrome_number(n):
    rev = reverse_number(n)
    if rev == n:
        print(f"{n} is a Palindrome number ✅\n")
    else:
        print(f"{n} is NOT a Palindrome number ❌\n")

# Function 7: Check if a number is Prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Function 8: Check if a string is Palindrome
def is_palindrome_string(s):
    rev = reverse_string(s)
    if s == rev:
        print(f"'{s}' is a Palindrome string ✅\n")
    else:
        print(f"'{s}' is NOT a Palindrome string ❌\n")

# ------------------------------------------------------------
# MAIN PROGRAM
# ------------------------------------------------------------
while True:
    print("=== PYTHON MULTI-FUNCTION PROGRAM ===")
    print("1. Sum of N numbers")
    print("2. Reverse a number")
    print("3. Reverse a string")
    print("4. Find factorial")
    print("5. Number Guessing Game")
    print("6. Check Palindrome (Number)")
    print("7. Check Prime number")
    print("8. Check Palindrome (String)")
    print("9. Exit")

    choice = int(input("\nEnter your choice (1-9): "))

    if choice == 1:
        n = int(input("Enter a number: "))
        sum_of_numbers(n)

    elif choice == 2:
        n = int(input("Enter a number: "))
        reverse_number(n)

    elif choice == 3:
        s = input("Enter a string: ")
        reverse_string(s)

    elif choice == 4:
        n = int(input("Enter a number: "))
        print(f"The factorial of {n} is {factorial(n)}\n")

    elif choice == 5:
        guessing_game()

    elif choice == 6:
        n = int(input("Enter a number: "))
        is_palindrome_number(n)

    elif choice == 7:
        n = int(input("Enter a number: "))
        if is_prime(n):
            print(f"{n} is a Prime number ✅\n")
        else:
            print(f"{n} is NOT a Prime number ❌\n")

    elif choice == 8:
        s = input("Enter a string: ")
        is_palindrome_string(s)

    elif choice == 9:
        print("Exiting program... 👋")
        break

    else:
        print("Invalid choice! Try again.\n")
