from struct import unpack
from turtle import Turtle

from prices import EGG_PRICES

# Constants
FONT = ("Arial", 12, "bold")

EGG_NAMES = ['Starter', 'Normal', 'Golden', 'Mystery', 'Rainbow', 'Sol']
# Egg turtles
starterEgg = Turtle()
normalEgg = Turtle()
goldenEgg = Turtle()
mysteryEgg = Turtle()
rainbowEgg = Turtle()
solEgg = Turtle()

starterEgg.speed(0)
normalEgg.speed(0)
goldenEgg.speed(0)
mysteryEgg.speed(0)
rainbowEgg.speed(0)
solEgg.speed(0)



starterEgg.shape("circle")
normalEgg.shape("circle")
goldenEgg.shape("circle")
mysteryEgg.shape("circle")
rainbowEgg.shape("circle")
solEgg.shape("circle")

starterEgg.color("brown")
normalEgg.color("gray")
goldenEgg.color("gold")
mysteryEgg.color("purple")
rainbowEgg.color("red")
solEgg.color("cyan")

starterEgg.shapesize(3, 3)
normalEgg.shapesize(3, 3)
goldenEgg.shapesize(3, 3)
mysteryEgg.shapesize(3, 3)
rainbowEgg.shapesize(3, 3)
solEgg.shapesize(3, 3)

starterEgg.up()
normalEgg.up()
goldenEgg.up()
mysteryEgg.up()
rainbowEgg.up()
solEgg.up()

starterEgg.goto(-250, 100)
normalEgg.goto(0, 100)
goldenEgg.goto(250, 100)
mysteryEgg.goto(-250, -100)
rainbowEgg.goto(0, -100)
solEgg.goto(250, -100)

# Egg name labels
starterLabel = Turtle()
normalLabel = Turtle()
goldenLabel = Turtle()
mysteryLabel = Turtle()
rainbowLabel = Turtle()
solLabel = Turtle()

starterLabel.speed(0)
normalLabel.speed(0)
goldenLabel.speed(0)
mysteryLabel.speed(0)
rainbowLabel.speed(0)
solLabel.speed(0)

starterLabel.up()
normalLabel.up()
goldenLabel.up()
mysteryLabel.up()
rainbowLabel.up()
solLabel.up()

starterLabel.ht()
normalLabel.ht()
goldenLabel.ht()
mysteryLabel.ht()
rainbowLabel.ht()
solLabel.ht()

starterLabel.goto(-250, 0)
normalLabel.goto(0, 0)
goldenLabel.goto(250, 0)
mysteryLabel.goto(-250, -200)
rainbowLabel.goto(0, -200)
solLabel.goto(250, -200)

egg_turtles = {
    "Starter": (starterEgg, starterLabel),
    "Normal": (normalEgg, normalLabel),
    "Golden": (goldenEgg, goldenLabel),
    "Mystery": (mysteryEgg, mysteryLabel),
    "Rainbow": (rainbowEgg, rainbowLabel),
    "Sol": (solEgg, solLabel)
}

def show_eggs():
    # show all egg turtles
    for data in egg_turtles.items():
        id, turtles = data # tuples, same as luau, so they split into these two variables
        egg, label = turtles
        egg.st()
        label.write(f"{id}\n({EGG_PRICES[id]} Coins)", align="center", font=FONT)

def hide_eggs():
    for data in egg_turtles.items():
        _, turtles = data
        egg, label = turtles
        egg.ht()
        label.clear()

hide_eggs()

print("Loaded Eggs")
