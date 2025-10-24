def reversing_num(n):
    rev=0
    while n>0 :
        digit=n%10  # we get the last digit from here. 
        rev= rev*10 + digit  #Reversing logic.
        n//=10 # we revove the last digit as it is already reversed. 
    print(f"The Reversed no. is {rev}")
    
    
num=int(input("Enter the number to reverse : "))
reversing_num(num)

