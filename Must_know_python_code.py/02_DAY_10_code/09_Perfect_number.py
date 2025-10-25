'''
Perfect number is a number whose all the divisor(excluding itself) sum
is equal to the itself.

ex: 6 = divisor ( 1,2,3,6)
sum of all divisor of 6 excluding itself : 1+2+3= 6 

Therefore 6 is a perfect number. 


ALGO :

1. Logic to Find a Perfect Number in Python
2. Take a number n as input.
3. Find all divisors of n excluding n.
4. Sum the divisors.
5. If the sum equals n, it’s a perfect number.
'''

def Finding_Sum_of_divisor(num):
    sum_of_divisor=0
    for i in range (1,num):
        if num%i==0 :
            sum_of_divisor+=i
    
    print("Sum of the divisor: ", sum_of_divisor)
    if sum_of_divisor == num : 
        print(f"The num: {num} , is a perfect number. ")
            
            
'''
            REAL LIFE PRACTICAL USES OF PERFECT NUMBERS

1. Mathematics and Number Theory
        - Perfect numbers are studied for their unique properties.
        - Helps in research, proofs, and understanding patterns in integers.

2. Cryptography
        - Certain cryptographic algorithms explore properties of perfect numbers.
        - Useful in designing secure systems.

3. Teaching and Education
        - Perfect numbers are used as examples in math classes to explain factors and divisors.
        - Helps students understand divisibility and sum of factors.

4. Algorithm Practice
        - Checking for perfect numbers helps in learning loops, conditional statements, and efficiency.
        - Useful for coding exercises and competitive programming.

5. Historical and Recreational Math
        - Ancient mathematicians studied perfect numbers for mystical and recreational purposes.
        - Can be used in puzzles or brain teasers.

6. Pattern Recognition
        - Analyzing perfect numbers can help in recognizing mathematical patterns.
        - Useful in research and data analysis of number sequences.

7. Testing Computational Limits
        - Generating large perfect numbers can test efficiency and performance of algorithms.
        - Helps in benchmarking software or teaching optimization techniques.

'''
