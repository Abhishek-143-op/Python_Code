
#Function for max and min value. 
def max_and_min_num_using_function (list1) :
    
    
    largest_num = max(list1)
    smallest_num = min(list1)
    
    print(f"The largest number in {list1} is : {largest_num} ")
    print(f"The smallest number in {list1} is : {smallest_num}")
    
    
#Function of inputing the element in Lists. 
def Input_element_in_list():
    List=[]
    num_of_element_in_list = int(input("Enter the number of element in list : "))   

    while num_of_element_in_list > 0:#run loop until all the element entered in List.

        #runs For loop for counting the no. of elements in Lists . 
        for i in range ( 1, num_of_element_in_list+1):

            #List_element-= It is used to enter the all the element.
            List_element= int(input(f"Enter the elements in List [{i}]: "))

            List.append(List_element)#Function used to append element in list. 

            #Bases condition which stops the outtermost loop. 
            num_of_element_in_list -=1 
    return List

    #Calling the function for max and min no. in List. 
max_and_min_num_using_function(Input_element_in_list())



'''
            REAL LIFE PRACTICAL USES OF FINDING LARGEST AND SMALLEST NUMBER IN A LIST

1. Stock Market Analysis
        - Find the highest and lowest stock prices in a dataset.
        - Helps investors make buy/sell decisions and analyze trends.

2. Weather Data Analysis
        - Determine maximum and minimum temperatures in a month/year.
        - Useful for forecasting, climate studies, and agriculture planning.

3. Student Scores and Grades
        - Find highest and lowest marks in a class or exam.
        - Helps in ranking students, awarding scholarships, or identifying weak areas.

4. Sales and Business Analytics
        - Identify best-selling and least-selling products.
        - Helps businesses optimize inventory and marketing strategies.

5. Financial Records
        - Determine largest and smallest transactions or expenses.
        - Helps in budgeting, auditing, and fraud detection.

6. Sports Statistics
        - Find highest and lowest scores, distances, or timings.
        - Useful for performance analysis and record-keeping.

7. Sensor Data Monitoring
        - Identify peak and minimum readings from sensors (temperature, pressure, speed, etc.).
        - Useful for monitoring equipment or environmental conditions.

8. Resource Management
        - Determine largest and smallest usage of resources (water, electricity, CPU usage).
        - Helps in optimization and planning.

'''
