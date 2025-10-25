'''
=======================VIP CODE=====================================================
'''

#Listing prime number and counting prime number 
def is_prime_in_range( start, end):
    prime=[] # we are inserting the element in empty list (all prime numbers.)
    count=0 # for counting the no. of prime numbers. 
    for number in range (start,end+1):
        if number >= 2:
            for j in range (2, int(number**0.5) +1):
                if number%j==0:
                    break
            else:
                prime.append(number)
                count+=1
    return prime, count #========Important concept function returning more than 1 value.

start = int(input("Enter the starting point of range : "))
end = int (input("Enter the ending point of range : "))

prime_number , count = is_prime_in_range(start,end)
print(f"The prime number in range ({start},{end}) are :{prime_number}")
print(f"The no. of prime number in range ({start}, {end} are: {count})")      
    
    
'''
            REAL LIFE PRACTICAL USES OF FINDING PRIME NUMBERS IN A RANGE

1. Cryptography and Data Security
        - Prime numbers are the backbone of encryption algorithms (e.g., RSA).
        - Generating primes in a range helps create secure encryption keys.

2. Random Number Generation
        - Primes are used in algorithms to generate pseudo-random numbers.
        - Ensures better distribution and unpredictability.

3. Coding and Hashing
        - Hash functions often use prime numbers to reduce collisions.
        - Finding primes helps in designing efficient hash tables.

4. Network Design and Communication
        - Prime numbers help in frequency hopping and avoiding interference.
        - Selecting primes in a range ensures optimal allocation of channels.

5. Mathematical Research and Education
        - Prime numbers in a range are studied for number theory problems.
        - Useful in educational tools and teaching exercises.

6. Game Development
        - Primes can be used for procedural generation or scoring logic.
        - Ensures uniqueness in certain algorithms.

7. Scheduling and Resource Allocation
        - Prime intervals reduce overlap in cyclic scheduling.
        - Helps optimize timing in manufacturing or IT tasks.

8. Puzzle and Problem Solving
        - Many programming puzzles, coding contests, or challenges use primes.
        - Finding primes in a range is a basic but essential logic.

'''
