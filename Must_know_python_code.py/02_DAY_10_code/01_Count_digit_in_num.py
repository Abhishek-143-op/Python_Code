def counting_digits (n):
    count=0
    while n>0 : 
        digit=n%10
        count+=1
        n //=10
    return count 

num= int(input("Enter the number to check how many digits are there in it : "))

print(f"The no. of digit in {num} are : {counting_digits(num)}")
    


'''
            REAL LIFE PRACTICAL USES OF THIS LOGIC 
            
1. PIN or Password Validation
        -Banks or apps require 4-digit PINs.
        -Code ensures the user enters exactly 4 digits.


2. Credit/Debit Card Number Validation
        -Cards usually have 16 digits.
        -Digit count check prevents incorrect entries before processing.


3. Mobile Number Verification
        -Mobile numbers often need 10 digits.
        -Before saving numbers in a database, check if the input is valid.


4. Student/Employee ID Validation
        -IDs may have fixed lengths (e.g., 6 digits for employees).
        -Count digits to ensure valid format.


5. Data Cleaning in Databases
        -When working with datasets, digit count helps filter wrong entries (e.g., extra digits in phone numbers or account numbers).


6. Lottery or Ticket Number Checks
        -Lotteries often require numbers of specific length.
        -Digit counting ensures tickets are valid.


7. Meter Reading or Bill Numbers
        -Utilities (electricity, water) may use fixed-length numbers.
        -Count digits before storing in the billing system.


8. Security Systems
        -When entering numeric codes for doors or alarms, checking digit count ensures system integrity.            
            

'''