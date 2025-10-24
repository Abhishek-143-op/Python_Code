def sum_of_digits(n):
    temp=n #created to use in the last final print line of the function . 
    rev=0
    while n>0:
        
        digit=n%10 # Extract the last digit of number.
        rev +=digit #Logic for the sum.
        n //=10 #Removing the last digit as it is already added. 
    print(f"The Sum of the digit of num {temp} is {rev}")
    
num= int(input("Enter the no. for addition of its digits : "))
sum_of_digits(num)

    
