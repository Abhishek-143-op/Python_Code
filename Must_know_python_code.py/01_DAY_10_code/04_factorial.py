#Factorail Using the function .

def factorial():
    n=int(input("Enter the no. for the factorial : "))
    fact=1
    if n!=0 or n>0:
        for i in range (1,n+1):
             fact= fact*i
             print(fact)
    else:
        print("The factorial of the 0 using only function is : 1 and Factorail of -ve no. is not possible  ")
            
    print(f"The factorial of the {n} is {fact}")

factorial()



#Factorial Using the Recurssion .

def factorail_recursion(n):
    if n==0 or n==1:
       return 1
    else: 
        return n*factorail_recursion(n-1)
    
num=int(input("Enter the number for the factorial : "))
print(f"The factorial of {num} using Recursion is : {factorail_recursion(num)}")