"""
Fake Login - Practice with input, print, and conditionals
A fun prank to make it look like you're hacking!
"""

import time


def fake_login():
    """Simulate a login system with username and password check"""
    
    # Predefined credentials
    username = 'kylie'
    password = 'secretpassword'
    
    # Get user input
    username_input = input('Username: ')
    password_input = input('Password: ')
    
    # Check credentials and provide appropriate response
    if username_input == username and password_input == password:
        print('Access granted')
        print('Please wait')
        time.sleep(5)
        print('Ok... Loading...')
        time.sleep(1)
        print('...')
        time.sleep(1)
        print('...')
        print('Alright you have security clearance. Pulling up the secret mainframe.')
    elif username_input == username and password_input != password:
        print('Password incorrect')
    elif username_input != username and password_input == password:
        print('Username incorrect')
    else:
        print('You might wanna check both fields...')


# Run the fake login
if __name__ == "__main__":
    fake_login()
