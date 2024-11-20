"""
Random Selector - Choose a random item from a list
Great for making decisions like who to call!
"""

import random


# List of friends to choose from
friends = [
    'Olek',
    'Carmela',
    'Laura',
    'Megan',
    'Keith',
    'Anna',
    'Skyler',
    'Amy',
    'Nadya'
]

# randomly choose a friend using random.choice()
selected = random.choice(friends)

print('Who should I facetime today?')
print(selected)
