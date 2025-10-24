




def sum_using_loop():
    
    num1 = int(input("Enter the number upto where you want to sum : "))
    
    sum=0 
    for i in range (1,num1+1):
        sum=sum+i
        
    print(f"The sum upto {num1} number is : {sum}")

sum_using_loop()