def Palindrome_string_using_loop(n):
    rev=""
    for chr in n:
        rev=chr + rev
        
    print(f"reversed string : {rev}. ")
    
    if rev==n: 
        print(f"The string {n} is palindrome. ")
    else: 
        print(f"The string {n} is not Palindrome. ")
        
string1=input("Enter the string 1 : ")
Palindrome_string_using_loop(string1)

def Plaindrome_string_using_function (n) :
    rev=n[::-1]
    print(f"The Reversed string is {rev}")
    if rev== n :
        print(f"The string {n} is Palindrome.")
    else:
        print(f"The string {n} is not Palindrome. ")
        
string2=input("Enter the string 2 :")
Palindrome_string_using_loop(string2)
    