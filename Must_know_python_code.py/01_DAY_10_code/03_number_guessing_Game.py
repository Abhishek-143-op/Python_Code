import random 

def num_Guess_Game():
    secret_num= random.randint(1,10)
    #|-------------------------------|
    #               |
    #Important concept must know . 


    num_to_Guess=int(input("Enter the number to guess in between (1-10): "))

    print(f"Your Guessed no. is : {num_to_Guess}")
    print(f"Computer Guessed no. is : {secret_num}")

    if secret_num == num_to_Guess:
        print("Contratulation !! your gussed and computer Gussed no. is same  ")
    else:
        print("OOps! Guess again ... ")
        
num_Guess_Game()