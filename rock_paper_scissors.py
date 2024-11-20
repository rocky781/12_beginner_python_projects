"""
Rock Paper Scissors - Classic game against the computer
Uses functions and conditional logic to determine winner
"""

import random


def play():
    """Main game function - takes user input and plays against computer"""
    user = input("What's your choice? 'r' for rock, 'p' for paper, 's' for scissors\n")
    
    # Computer randomly selects rock, paper, or scissors
    computer = random.choice(['r', 'p', 's'])
    
    # Check for tie
    if user == computer:
        return "It's a tie!"
    
    # Check if user wins
    if is_win(user, computer):
        return 'You won!'
    
    # If not tie and not user win, then computer won
    return 'You lost!'


def is_win(player, opponent):
    """
    Determine if player wins against opponent
    Rules: Rock beats Scissors, Scissors beats Paper, Paper beats Rock
    Returns True if player wins, False otherwise
    """
    # r > s, s > p, p > r
    if (player == 'r' and opponent == 's') or \
       (player == 's' and opponent == 'p') or \
       (player == 'p' and opponent == 'r'):
        return True
    return False


# Run the game
if __name__ == "__main__":
    result = play()
    print(result)
