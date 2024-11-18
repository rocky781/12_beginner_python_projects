"""
Hangman - Classic word guessing game
Guess letters to reveal the hidden word before you run out of lives!
"""

import random


def load_words():
    """Load word list for hangman game"""
    words = [
        'apple', 'banana', 'cherry', 'dragon', 'elephant',
        'flower', 'guitar', 'hamburger', 'island', 'jupiter',
        'kangaroo', 'lemon', 'mountain', 'notebook', 'ocean',
        'pizza', 'quantum', 'rainbow', 'sunflower', 'tiger',
        'umbrella', 'volcano', 'waterfall', 'xylophone', 'zebra'
    ]
    return words


def display_board(word, guessed_letters):
    """Display the current state of the word with guessed letters revealed"""
    display = []
    for letter in word:
        if letter in guessed_letters:
            display.append(letter)
        else:
            display.append('_')
    return ' '.join(display)


def hangman():
    """Main hangman game function"""
    # Load words and pick one randomly
    words = load_words()
    word = random.choice(words)
    
    # Game state
    guessed_letters = set()
    lives = 6
    
    print("=" * 40)
    print("HANGMAN")
    print("=" * 40)
    print(f"Word has {len(word)} letters")
    print("You have 6 lives\n")
    
    # Main game loop
    while lives > 0:
        # Show current board
        print(display_board(word, guessed_letters))
        print(f"\nLives remaining: {lives}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        
        # Get user guess
        guess = input("\nGuess a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter!")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
        
        # Add to guessed letters
        guessed_letters.add(guess)
        
        # Check if guess is in word
        if guess in word:
            print(f"Good job! '{guess}' is in the word!")
            
            # Check if all letters are guessed
            if all(letter in guessed_letters for letter in word):
                print(f"\nCongratulations! You guessed the word: {word}")
                break
        else:
            lives -= 1
            print(f"Sorry, '{guess}' is not in the word!")
    
    # Check if player lost
    if lives == 0:
        print(f"\nGame over! The word was: {word}")


if __name__ == "__main__":
    hangman()
