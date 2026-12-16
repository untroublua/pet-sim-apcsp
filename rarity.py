from inventory import PETS, inventory
import random

# weight system
# Each pet: (effect type, amount, chance %)
# Chances within each egg add up to 100
# name: (type, value, weight)
PET_STATS: dict[str, dict[str, tuple[str, float, float]]] = {
    # Starter
    "Starter": {
        "Dog": ("add", 1, 30),
        "Cat": ("add", 1, 30),
        "Wolf": ("mult", 1.1, 25),
        "Sheep": ("add", 2, 15),
    },

    # Normal
    "Normal": {
        "Goat": ("add", 2, 25),
        "Mammoth": ("mult", 1.2, 20),
        "Unicorn": ("mult", 1.3, 15),
        "Goblin": ("add", 3, 15),
        "T-Rex": ("mult", 1.5, 15),
        "Ninja": ("mult", 1.75, 10),
    },

    # Golden
    "Golden": {
        "Gilded Monkey": ("mult", 2, 40),
        "24k Recently": ("mult", 2.5, 30),
        "Unravelling Alien": ("mult", 3, 20),
        "Solaced Hawk": ("mult", 4, 10),
    },
    # Mystery
    "Mystery": {
        "Demon": ("add", 10, 20),
        "Zeus": ("mult", 5, 15),
        "Archangel": ("mult", 6, 15),
        "Servant": ("add", 15, 15),
        "Random Kid": ("mult", 4, 15),
        "Niosha": ("mult", 8, 10),
        "Aizo": ("mult", 10, 10),
    },
    # Rainbow
    "Rainbow": {
        "Awakened Cat": ("mult", 12, 25),
        "Shiny Zebra": ("mult", 15, 20),
        "Spectral Leviathan": ("mult", 20, 20),
        "Ionized Machina": ("mult", 25, 20),
        "Nande": ("mult", 50, 15),
    },
    # Sol
    "Sol": {
        "Luminosity": ("mult", 30, 20),
        "Oppression": ("mult", 40, 15),
        "Dreammetric": ("mult", 60, 15),
        "Illusionary": ("mult", 75, 15),
        "Helios": ("mult", 100, 15),
        "Gaze": ("mult", 150, 10),
        "ABOMINATION": ("mult", 250, 10),
    }
}

def hatch(egg: str):
    egg_data = PET_STATS[egg]

    # make a list with the weights for each pet inside the egg
    weights: list[float] = []
    for pet in egg_data:
        weight = float(egg_data[pet][2])
        weights.append(weight)

    # from the egg data just get the list of all the indexes (pet names)
    pet_names = list(egg_data)
    # randomly pick a pet from the table with the weights we gave it
    pet = random.choices(pet_names, weights=weights)[0]

    #returndat
    return pet
