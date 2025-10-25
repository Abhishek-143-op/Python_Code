
    #using the maths formula :   =========EFFICIENT==========
    #hcf * Lcm = a *b (a,b = any no. )
    #lcm = a*b//hcg
    
    
#Efficient code .
def GCD (a,b): #Eculidian algo. 

    while b!=0 :
        a, b = b, a%b

    print(f"HCF : {a}")
    return a

def LCM (a,b):
    LCM = (a*b)//GCD(a,b)
    print(f"The LCM of {a} and {b} by efficient code : {LCM}")

a = int(input("Enter the value of a : "))
b = int(input("Enter the value of b : "))

LCM(a,b)



#Not very efficient code : 



# LCM using loop
# start from the max of a and b
def Not_efficient_LCM(a,b):
    lcm = max(a, b)

    while True:
        if lcm % a == 0 and lcm % b == 0:
            break
        lcm += 1

    print(f"LCM of {a} and {b} is by not efficient code : {lcm}")
    
Not_efficient_LCM(a,b)


'''
            REAL LIFE PRACTICAL USES OF FINDING LCM

1. Scheduling Events
        - LCM is used to find the first time multiple recurring events coincide.
        - Helps in planning meetings, shifts, or recurring maintenance.

2. Traffic Light Coordination
        - LCM helps synchronize traffic signals to avoid congestion.
        - Ensures smooth traffic flow in cities.

3. Machinery and Gear Systems
        - LCM determines when rotating parts with different cycles align.
        - Useful in mechanical engineering and robotics.

4. School Timetables
        - Helps schedule classes that occur at different intervals without conflicts.
        - Ensures efficient allocation of classrooms and teachers.

5. Music and Rhythm Alignment
        - LCM aligns beats or repeating sequences in music.
        - Useful for composing harmonious patterns.

6. Computer Systems and Networks
        - LCM is used in task scheduling and resource allocation.
        - Ensures periodic tasks run without overlaps.

7. Manufacturing and Production Cycles
        - Helps determine when multiple production cycles meet for maintenance.
        - Optimizes workflow and reduces downtime.

8. Problem Solving in Math and Coding
        - Many algorithmic problems use LCM for calculations with multiple numbers.
        - Essential in number theory and programming challenges.

'''
