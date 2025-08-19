import random

#all the options in the array are Bengals players
array = ["Burrow", "Chase", "Brown", "Higgens"]

#function
def get_random_player():
    #radnomly selects a player
    return random.choice(array)
#shows the random player
print(get_random_player())

