def reversing_string():
    string_to_revese=input("Enter the string to reverse : ")
    
    rev=""
    for ch in string_to_revese:
        rev= ch+rev
        print(rev)
        
    print(f"The Reversed string using the loop is : {rev}")
    
    print(f"The Reversed string using String Slicing Conpets :  {string_to_revese[::-1]}")
    
reversing_string()
    