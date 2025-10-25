def leap_year(year):
    # for centuary year to leap : 
    if (year %400 == 0 ): # and year %100 ==0 --- some used this 
                          #but if year divisible by 400 it is also already.
                          # divisible by 100 so we directly use only year %400 == 0 
        print(f"{year} is leap year. ")
    elif (year %4 == 0) and (year % 100 !=0) : 
        print(f"{year} is leap year . ")
    else:
        print(f"{year} is not leap year ")
        
year= int(input("Enter the year to check if it is leap year or not : "))
leap_year(year)

'''
            REAL LIFE PRACTICAL USES OF LEAP YEAR LOGIC
            
1. Calendar Applications
        - Calendar apps need to correctly account for February 29.
        - Leap year logic ensures dates are accurate and prevent scheduling errors.

2. Birthday Calculations
        - People born on February 29 need special handling for non-leap years.
        - Leap year checking ensures correct age calculation and birthday reminders.

3. Event Planning
        - Annual events and contracts must account for extra day in leap years.
        - Ensures accurate duration, deadlines, and anniversaries.

4. Software Date Validation
        - Systems that store dates must reject invalid dates like Feb 29 in non-leap years.
        - Leap year logic prevents data entry errors in forms, databases, and apps.

5. Astronomy and Space Applications
        - Precise date calculations are required for tracking celestial events.
        - Leap year adjustments maintain synchronization with Earth’s orbit.

6. Payroll and HR Systems
        - Salary and leave calculations may depend on the number of days in the year.
        - Leap year check ensures correct computation for February and annual leave.

7. Financial Calculations
        - Interest, loan schedules, and insurance premiums may require day counts.
        - Leap year logic ensures accurate calculation over long periods.

8. Historical and Scientific Research
        - Researchers studying events over centuries need accurate date calculations.
        - Leap year determination helps maintain chronological accuracy.
'''
