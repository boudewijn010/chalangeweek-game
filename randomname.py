import random


# namen F1 mensen
def generate_random_names():
    names = [
        "Max Verstappen",
        "George Russell",
        "Charles Leclerc",
        "Lewis Hamilton",
        "Lando Norris",
        "Carlos Sainz",
        "Fernando Alonso",
        "Sebastian Vettel",
    ]
    return random.sample(names, 4)


racer1, racer2, racer3, racer4 = generate_random_names()

print("racer1:", racer1)
print("racer2:", racer2)
print("racer3:", racer3)
print("racer4:", racer4)
