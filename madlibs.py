"""
Madlibs - A fun word game using Python string concatenation
This project takes user inputs and creates a funny story
"""

# Get user inputs for different word types
adjective = input("Adjective: ")
verb1 = input("Verb: ")
verb2 = input("Verb: ")
famous_person = input("Famous person: ")

# Create the madlib using an f-string for clean string formatting
madlib = f"Computer programming is so {adjective}! It makes me so excited all the time because \
I love to {verb1}. Stay hydrated and {verb2} like you are {famous_person}!"

# Display the final story to the user
print(madlib)
