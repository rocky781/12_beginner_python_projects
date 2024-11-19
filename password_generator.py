"""
Password Generator - Create secure random passwords
Generate strong passwords with letters, numbers, and symbols
"""

import random
import string


def generate_password(length=12, use_digits=True, use_special=True):
    """
    Generate a random password with specified requirements
    
    Args:
        length: Length of password (default: 12)
        use_digits: Include numbers (default: True)
        use_special: Include special characters (default: True)
    
    Returns:
        Randomly generated password string
    """
    # Start with lowercase and uppercase letters
    characters = string.ascii_letters  # a-z and A-Z
    
    # Add digits if requested
    if use_digits:
        characters += string.digits  # 0-9
    
    # Add special characters if requested
    if use_special:
        characters += string.punctuation  # !@#$%^&*() etc.
    
    # Generate random password
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return password


def main():
    """Main function to interactively generate passwords"""
    print("=" * 40)
    print("PASSWORD GENERATOR")
    print("=" * 40)
    
    # Get password length
    length_input = input("Password length? (default 12): ")
    length = int(length_input) if length_input else 12
    
    # Get preferences
    use_digits = input("Include numbers? (y/n, default y): ").lower() != 'n'
    use_special = input("Include special characters? (y/n, default y): ").lower() != 'n'
    
    # Generate password
    password = generate_password(length, use_digits, use_special)
    
    print(f"\nGenerated Password: {password}")
    print("Remember to store your password safely!")


if __name__ == "__main__":
    main()
