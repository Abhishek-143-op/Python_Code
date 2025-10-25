def fabonacci_series(n):
        # Fibonacci series up to n terms   

    a, b = 0, 1
    print("Fibonacci series:", end=" ") 

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b 

num=int(input("Enter the no. upto you want to run favonacci series : "))
fabonacci_series(num)


'''
            REAL LIFE PRACTICAL USES OF FIBONACCI SERIES

1. Nature and Biology
        - Fibonacci numbers appear in natural patterns like sunflower seeds, pine cones, and flower petals.
        - Helps biologists and botanists study growth patterns and plant structures.

2. Stock Market and Financial Analysis
        - Fibonacci retracement levels are used by traders to predict support and resistance.
        - Helps in technical analysis of stocks and commodities.

3. Computer Algorithms
        - Used in recursive algorithms, dynamic programming, and data structures (e.g., Fibonacci heap).
        - Useful in optimizing complex computations.

4. Art and Architecture
        - Fibonacci numbers are used to create aesthetically pleasing designs and proportions.
        - Helps artists and architects maintain balance in designs.

5. Music Composition
        - Notes and rhythms can be structured based on Fibonacci patterns.
        - Helps composers create harmonious sequences.

6. Game Development
        - Fibonacci sequences are used for level designs, scoring, or procedural generation.
        - Ensures balanced progression in games.

7. Coding Education
        - Teaching recursion and iterative programming using Fibonacci series.
        - Helps students understand algorithmic logic and efficiency.

8. Nature-Inspired Simulations
        - Used in computer graphics to simulate natural growth or patterns.
        - Helps in animation, simulations, and visual effects.

'''
