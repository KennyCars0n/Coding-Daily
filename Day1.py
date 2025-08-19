import random

array = ["Burrow", "Chase", "Brown", "Higgens"]

def get_random_player():
    return random.choice(array)

print(get_random_player())
