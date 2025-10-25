'''
            MIXED PYTHON PROGRAM: NUMBER & STRING UTILITIES
This program demonstrates multiple concepts in Python:
1. Count digits in a number
2. Count vowels in a string
3. Check for leap year
4. Prime numbers in a given range
5. Find largest and smallest numbers in a list
6. Generate Fibonacci series
7. Find GCD (HCF) of two numbers
8. Find LCM of two numbers
9. Check if a number is perfect
'''

# -------------------- 1. Count digits in a number --------------------
num = int(input("Enter a number to count digits: "))
temp = num
count_digits = 0
while temp != 0:
    temp //= 10
    count_digits += 1
print(f"Number of digits in {num} is: {count_digits}")

# -------------------- 2. Count vowels in a string --------------------
string = input("Enter a string to count vowels: ")
vowels = "aeiouAEIOU"
count_vowels = 0
for ch in string:
    if ch in vowels:
        count_vowels += 1
print(f"Number of vowels in '{string}' is: {count_vowels}")

# -------------------- 3. Check leap year --------------------
year = int(input("Enter a year to check if it's a leap year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

# -------------------- 4. Prime numbers in a range --------------------
start = int(input("Enter start of range for prime numbers: "))
end = int(input("Enter end of range for prime numbers: "))
print(f"Prime numbers between {start} and {end} are:", end=" ")
for number in range(start, end + 1):
    if number >= 2:
        for j in range(2, int(number**0.5) + 1):
            if number % j == 0:
                break
        else:
            print(number, end=" ")
print()

# -------------------- 5. Largest and smallest number in a list --------------------
lst = list(map(int, input("Enter numbers for a list (space-separated): ").split()))
largest = lst[0]
smallest = lst[0]
for i in lst:
    if i > largest:
        largest = i
    if i < smallest:
        smallest = i
print(f"Largest number: {largest}, Smallest number: {smallest}")

# -------------------- 6. Fibonacci series --------------------
terms = int(input("Enter number of terms for Fibonacci series: "))
a, b = 0, 1
print("Fibonacci series:", end=" ")
for _ in range(terms):
    print(a, end=" ")
    a, b = b, a + b
print()

# -------------------- 7. GCD of two numbers --------------------
a = int(input("Enter first number for GCD: "))
b = int(input("Enter second number for GCD: "))
x, y = a, b
while b != 0:
    a, b = b, a % b
gcd = a
print(f"GCD of {x} and {y} is: {gcd}")

# -------------------- 8. LCM of two numbers --------------------
lcm = (x * y) // gcd
print(f"LCM of {x} and {y} is: {lcm}")

# -------------------- 9. Check perfect number --------------------
n = int(input("Enter a number to check if it's perfect: "))
sum_divisors = 0
for i in range(1, n):
    if n % i == 0:
        sum_divisors += i
if sum_divisors == n:
    print(f"{n} is a perfect number")
else:
    print(f"{n} is not a perfect number")
