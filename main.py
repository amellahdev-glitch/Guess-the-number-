import random


def generate_random_number():
    return random.randint(1, 10)
    
while True:

    user_numer = int(input("Enter a number between 1 and 10: "))
    computer_number = generate_random_number()
    print("computer number: ", computer_number)
    print("Your number: " ,  user_numer)

    if user_numer == computer_number:
        print("Congratulations! You guessed the number correctly.")
        break
    else:
        print("Sorry, you guessed the number incorrectly. Try again!")
        

