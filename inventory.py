from turtle import Turtle
from collections import Counter as count_pets

from fonts import SMALL_FONT

# Constants
FONT = ("Arial", 12, "bold")

# egg name: list of pets in that egg
PETS = {
    "Starter": ["Dog", "Cat", "Wolf", "Sheep"],
    "Normal": ["Goat", "Mammoth", "Unicorn", "Goblin", "T-Rex", "Ninja"],
    "Golden": ["Gilded Monkey", "24k Recently", "Unravelling Alien", "Solaced Hawk"],
    "Mystery": ["Demon", "Zeus", "Archangel", "Servant", "Random Kid", "Niosha", "Aizo"],
    "Rainbow": ["Awakened Cat", "Shiny Zebra", "Spectral Leviathan", "Ionized Machina", "Nande"],
    "Sol": ["Luminosity", "Oppression", "Dreammetric", "Illusionary", "Helios", "Gaze", "ABOMINATION"],
}

inventory: list[str] = []

inventory_turtle = Turtle()
inventory_turtle.up()
inventory_turtle.ht()
inventory_turtle.speed(0)
inventory_turtle.goto(0,0)

def show_inventory():
    inventory_turtle.clear()

    # this is what we set the displayed text to, it's gonna update
    text = ""

    # this function displays the amt of each pet in the inventory
    counts = count_pets(inventory)
    # index through the pet indexes (so the eggs)
    for egg, pets in PETS.items():
        # newline EGG_NAME |
        text += f"\n{egg} | "
        for pet in pets:
            # list of pet name: pet amount
            text += f"{pet}: {counts[pet]}, "
        text += "\n" # newline for each egg
    # print(text)
    inventory_turtle.clear()
    inventory_turtle.write(text, align="center", font=SMALL_FONT)

def hide_inventory():
    inventory_turtle.clear()
