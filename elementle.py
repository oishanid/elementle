import random

keys = ("name", "symbol", "number", "group", "period", "type", "state")

data = [
    ("Hydrogen", "H", 1, 1, 1, "nonmetal", "gas"),
    ("Helium", "He", 2, 18, 1, "nonmetal", "gas"),
    ("Lithium", "Li", 3, 1, 2, "metal", "solid"),
    ("Beryllium", "Be", 4, 2, 2, "metal", "solid"),
    ("Boron", "B", 5, 13, 2, "metalloid", "solid"),
    ("Carbon", "C", 6, 14, 2, "nonmetal", "solid"),
    ("Nitrogen", "N", 7, 15, 2, "nonmetal", "gas"),
    ("Oxygen", "O", 8, 16, 2, "nonmetal", "gas"),
    ("Fluorine", "F", 9, 17, 2, "nonmetal", "gas"),
    ("Neon", "Ne", 10, 18, 2, "nonmetal", "gas"),
    ("Sodium", "Na", 11, 1, 3, "metal", "solid"),
    ("Magnesium", "Mg", 12, 2, 3, "metal", "solid"),
    ("Aluminum", "Al", 13, 13, 3, "metal", "solid"),
    ("Silicon", "Si", 14, 14, 3, "metalloid", "solid"),
    ("Phosphorus", "P", 15, 15, 3, "nonmetal", "solid"),
    ("Sulfur", "S", 16, 16, 3, "nonmetal", "solid"),
    ("Chlorine", "Cl", 17, 17, 3, "nonmetal", "gas"),
    ("Argon", "Ar", 18, 18, 3, "nonmetal", "gas"),
    ("Potassium", "K", 19, 1, 4, "metal", "solid"),
    ("Calcium", "Ca", 20, 2, 4, "metal", "solid"),
    ("Scandium", "Sc", 21, 3, 4, "metal", "solid"),
    ("Titanium", "Ti", 22, 4, 4, "metal", "solid"),
    ("Vanadium", "V", 23, 5, 4, "metal", "solid"),
    ("Chromium", "Cr", 24, 6, 4, "metal", "solid"),
    ("Manganese", "Mn", 25, 7, 4, "metal", "solid"),
    ("Iron", "Fe", 26, 8, 4, "metal", "solid"),
    ("Cobalt", "Co", 27, 9, 4, "metal", "solid"),
    ("Nickel", "Ni", 28, 10, 4, "metal", "solid"),
    ("Copper", "Cu", 29, 11, 4, "metal", "solid"),
    ("Zinc", "Zn", 30, 12, 4, "metal", "solid"),
    ("Gallium", "Ga", 31, 13, 4, "metal", "solid"),
    ("Germanium", "Ge", 32, 14, 4, "metalloid", "solid"),
    ("Arsenic", "As", 33, 15, 4, "metalloid", "solid"),
    ("Selenium", "Se", 34, 16, 4, "nonmetal", "solid"),
    ("Bromine", "Br", 35, 17, 4, "nonmetal", "liquid"),
    ("Krypton", "Kr", 36, 18, 4, "nonmetal", "gas"),
    ]

elements = [dict(zip(keys, row)) for row in data]


def find_element(name):
    for e in elements:
        if e["name"].lower() == name:
            return e
    return None


def compare(guessed, answer):
    result = {}
    for property in ["number", "group", "period"]:
        ... # match, higher, or lower

    for property in ["type", "state"]:
        ... # match or no 

    return result

while True:
    element = random.choice(elements)

    won = False
    tries = 0
    max_tries = 8

    while tries < max_tries:
        guess = input("Guess an element: ").strip().lower()
        guessed = find_element(guess)
        if guessed is None:
            print("That's not an element I know...")
            continue

        if guessed == element:
            print(f"You chose the right element: {element['name']}! Congratulations!")
            won = True
            break
        else:
            print(f"Nope, try again. Tries Left: {max_tries - tries - 1}")
        tries += 1
    if not won:
        print(f"The answer was {element['name']}.")

    cont = input("Would you like to play again (yes/no)? ")
    if cont.lower().strip() == "yes":
        continue
    else:
        break
    
print("Thanks for playing my game!")