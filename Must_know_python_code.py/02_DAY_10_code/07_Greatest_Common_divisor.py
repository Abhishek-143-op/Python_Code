def GCD_not_efficient():
    a=int(input("Enter the number a for GCD : "))
    b=int(input("Enter the number b for GCD : "))
    
    if a > b : 
        min= b
    else: 
        min =a 
        

    for i in range (1,min+1):
        if a%i==0 and b%i==0 : 
            hcf=i 
            
    print(f"The HCF of {a} , {b} is : {hcf}")# i = hcf 
        
GCD_not_efficient()


def GCD_efficient(): #also known as Euclidean algorithm .
    a= int(input("Enter the value of a : "))
    b= int(input("Enter the value of b : "))
    x,y=a,b
    while b!=0 :
        a,b=b, a%b

    print(f"The HCF or GDC of {x} and {y} = {a}")
    
GCD_efficient()

'''
            REAL LIFE PRACTICAL USES OF FINDING GCD (HCF)

1. Fraction Simplification
        - GCD is used to reduce fractions to their simplest form.
        - Helps in mathematics, finance, and educational tools.

2. Tiling Problems
        - Finding the largest square tile that fits exactly into rectangular areas.
        - Ensures no leftover material when cutting tiles, carpets, or cloth.

3. Scheduling Events
        - Determining intervals for events that occur repeatedly.
        - Helps find common repeating cycles without conflicts.

4. Gear and Machinery Design
        - GCD helps in designing gears with integer teeth ratios.
        - Ensures smooth mechanical operation without slipping.

5. Data Synchronization
        - Finding a common cycle for repeated tasks in computers or networks.
        - Helps optimize CPU scheduling and resource allocation.

6. Music and Rhythms
        - GCD can help align beats or rhythm patterns.
        - Useful in music composition and sound engineering.

7. Problem Solving in Competitions
        - Many algorithmic and coding problems require finding GCD.
        - Essential for number theory-based challenges.

8. Ratio and Proportion Calculations
        - GCD helps simplify ratios for recipes, mixtures, and chemical solutions.
        - Ensures precise and balanced proportions.

'''
