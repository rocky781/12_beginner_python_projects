"""
Guessing Game - Two way number guessing game
Part 1: Computer picks a number, user guesses
Part 2: User picks a number, computer guesses
"""

import random


def guess(x):
    """Function where user guesses computer's random number"""
    random_number = random.randint(1, x)
    guess = 0
    
    # Keep looping until user guesses correctly
    while guess != random_number:
        guess = int(input(f'Guess a number between 1 and {x}: '))
        
        if guess < random_number:
            print('Sorry, guess again. Too low.')
        elif guess > random_number:
            print('Sorry, guess again. Too high.')
    
    print(f'Yay, congrats! You guessed the number {random_number}!')


def computer_guess(x):
    """Function where computer guesses user's number using binary search"""
    low = 1
    high = x
    feedback = ''
    
    print(f'Think of a number between {low} and {high}')
    
    # Computer keeps guessing until it finds the number
    while feedback != 'c':
        if low <= high:
            guess = random.randint(low, high)
        else:
            guess = low  # Fallback if range is invalid
        
        feedback = input(f'Is {guess} too high (H), too low (L), or correct (C)? ').lower()
        
        if feedback == 'h':
            high = guess - 1
        elif feedback == 'l':
            low = guess + 1
    
    print(f'The computer guessed your number {guess} correctly!')


# Main program
if __name__ == "__main__":
    print("=" * 50)
    print("GUESSING GAME - Choose your mode")
    print("=" * 50)
    print("1. You guess the computer's number")
    print("2. Computer guesses your number")
    
    choice = input("Enter 1 or 2: ")
    
    if choice == '1':
        upper_limit = int(input("Enter the upper limit: "))
        guess(upper_limit)
    elif choice == '2':
        upper_limit = int(input("Enter the upper limit: "))
        computer_guess(upper_limit)
    else:
        print("Invalid choice!")
