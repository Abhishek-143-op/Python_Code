#Plaindrome no. is a no. which is same in reading from right and left . 

#Using the fuctions : 
def reversing(n): #we require reversed no. to check palindrome so checking reversed no. in 
                  # different function. 
    
    #Logic for the Reversing the num. 
        rev =0 
        temp=n
        while n>0:
            digit = n %10
            rev = rev*10 +digit
            n //=10
        print(f"The Reversed no. is : {rev}")
        return rev

def palindrome(n):
    temp=n
    if reversing(n) == temp: #Palindrome Logic. 
        print(f"The no. {n}, is palindrome. ")
    else:
        print(f"The no. {n} is not a palindrome . ")
    
num=int(input("Enter the number to check if it is Palindrome or not : "))
palindrome(num)


#Using the jugad :

num1=input("Enter the no. to check if it is palindrome : ")

reversed_num = num1[::-1]

if num1.isnumeric :
    print(f"The reversed number is {reversed_num}")
    if num1== reversed_num:
        print(f"The number {num1} is palindrome ")
    else:
        print(f"The number {num1} is not palindrome ")
else:
    print("Please Enter the number : ")
    
    