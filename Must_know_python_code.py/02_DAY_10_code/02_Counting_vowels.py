def counting_vowels(n):
    count = 0
    
    for vw in n :
        if vw.lower() in {'a','e','i','o','u' } :
            count +=1
        
    print(f"The no. of vowels in {n} are : {count}")
        
string1=input("Enter the string to count vowels :")
counting_vowels(string1)
            
            
'''
            REAL LIFE PRACTICAL USES OF COUNTING VOWELS IN A STRING
            
1. Text Analysis and Readability
        - Counting vowels helps determine the readability of a text.
        - Can be used in educational tools to analyze sentence complexity.

2. Password Strength Checker
        - Some systems require passwords to contain a certain number of vowels.
        - Counting vowels ensures password complexity rules are met.

3. Linguistic Research
        - Analyzing the frequency of vowels in a language or text.
        - Helps study patterns in writing or speech.

4. Spell Checking or Text Validation
        - Certain words may be validated based on vowel count.
        - Ensures proper spelling or formatting in forms or software.

5. Game Development (Word Games)
        - Word games like Scrabble or Hangman may assign points based on vowels.
        - Counting vowels helps in scoring or validating words.

6. Speech Recognition Systems
        - Vowel detection improves phonetic analysis.
        - Counting vowels can assist in pronunciation scoring.

7. Data Cleaning and Text Processing
        - Removing or analyzing text entries with too few or too many vowels.
        - Helps in processing names, product codes, or survey responses.

8. Educational Applications
        - Tools for teaching children about vowels.
        - Counting vowels can help create exercises and quizzes.
'''
