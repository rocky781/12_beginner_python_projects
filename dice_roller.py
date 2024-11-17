"""
Dice Roller - Roll any number of dice with any number of sides
Fun for board games and learning about random numbers!
"""

import random


def roll_dice(num_dice=1, num_sides=6):
    """
    Roll a specified number of dice with a specified number of sides
    
    Args:
        num_dice: Number of dice to roll (default: 1)
        num_sides: Number of sides on each die (default: 6)
    
    Returns:
        List of random numbers representing dice rolls
    """
    rolls = []
    for _ in range(num_dice):
        roll = random.randint(1, num_sides)
        rolls.append(roll)
    return rolls


def main():
    """Main function to interactively roll dice"""
    print("=" * 40)
    print("DICE ROLLER")
    print("=" * 40)
    
    # Get number of dice
    num_dice_input = input("How many dice? (press Enter for 1): ")
    num_dice = int(num_dice_input) if num_dice_input else 1
    
    # Get number of sides
    num_sides_input = input("How many sides? (press Enter for 6): ")
    num_sides = int(num_sides_input) if num_sides_input else 6
    
    # Roll the dice
    results = roll_dice(num_dice, num_sides)
    
    # Display results
    print(f"\nRolling {num_dice} {num_sides}-sided dice...")
    print(f"Results: {results}")
    print(f"Total: {sum(results)}")


if __name__ == "__main__":
    main()
