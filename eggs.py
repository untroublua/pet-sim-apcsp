from turtle import Turtle

# Constants
FONT = ("Arial", 12, "bold")

EGG_NAMES = ['Starter', 'Normal', 'Golden', 'Mystery', 'Rainbow', 'Diamond']
# Egg turtles
starterEgg = Turtle()
normalEgg = Turtle()
goldenEgg = Turtle()
mysteryEgg = Turtle()
rainbowEgg = Turtle()
diamondEgg = Turtle()

starterEgg.speed(0)
normalEgg.speed(0)
goldenEgg.speed(0)
mysteryEgg.speed(0)
rainbowEgg.speed(0)
diamondEgg.speed(0)

starterEgg.shape("circle")
normalEgg.shape("circle")
goldenEgg.shape("circle")
mysteryEgg.shape("circle")
rainbowEgg.shape("circle")
diamondEgg.shape("circle")

starterEgg.color("brown")
normalEgg.color("gray")
goldenEgg.color("gold")
mysteryEgg.color("purple")
rainbowEgg.color("red")
diamondEgg.color("cyan")

starterEgg.shapesize(3, 3)
normalEgg.shapesize(3, 3)
goldenEgg.shapesize(3, 3)
mysteryEgg.shapesize(3, 3)
rainbowEgg.shapesize(3, 3)
diamondEgg.shapesize(3, 3)

starterEgg.up()
normalEgg.up()
goldenEgg.up()
mysteryEgg.up()
rainbowEgg.up()
diamondEgg.up()

starterEgg.goto(-250, 100)
normalEgg.goto(0, 100)
goldenEgg.goto(250, 100)
mysteryEgg.goto(-250, -100)
rainbowEgg.goto(0, -100)
diamondEgg.goto(250, -100)

# Egg names
starterEgg.name = "Starter"
normalEgg.name = "Normal"
goldenEgg.name = "Golden"
mysteryEgg.name = "Mystery"
rainbowEgg.name = "Rainbow"
diamondEgg.name = "Diamond"

# Egg name labels
starterLabel = Turtle()
normalLabel = Turtle()
goldenLabel = Turtle()
mysteryLabel = Turtle()
rainbowLabel = Turtle()
diamondLabel = Turtle()

starterLabel.up()
normalLabel.up()
goldenLabel.up()
mysteryLabel.up()
rainbowLabel.up()
diamondLabel.up()

# starterLabel.ht()
# normalLabel.ht()
# goldenLabel.ht()
# mysteryLabel.ht()
# rainbowLabel.ht()
# diamondLabel.ht()

starterLabel.goto(-250, 50)
normalLabel.goto(0, 50)
goldenLabel.goto(250, 50)
mysteryLabel.goto(-250, -150)
rainbowLabel.goto(0, -150)
diamondLabel.goto(250, -150)

# starterLabel.write("Starter", align="center", font=("Arial", 12, "bold"))
# normalLabel.write("Normal", align="center", font=("Arial", 12, "bold"))
# goldenLabel.write("Golden", align="center", font=("Arial", 12, "bold"))
# mysteryLabel.write("Mystery", align="center", font=("Arial", 12, "bold"))
# rainbowLabel.write("Rainbow", align="center", font=("Arial", 12, "bold"))
# diamondLabel.write("Diamond", align="center", font=("Arial", 12, "bold"))

# starterLabel.clear()
# normalLabel.clear()
# goldenLabel.clear()
# mysteryLabel.clear()
# rainbowLabel.clear()
# diamondLabel.clear()

egg_labels = [starterLabel, normalLabel, goldenLabel, mysteryLabel, rainbowLabel, diamondLabel]
egg_turtles = [starterEgg, normalEgg, goldenEgg, mysteryEgg, rainbowEgg, diamondEgg]

def show_eggs():
    # show all egg turtles
    for egg in egg_turtles:
        egg.st()
    for label in egg_labels:
        label.st()
        label.write(label.name, align="center", font=FONT)

def hide_eggs():
    for egg in egg_turtles:
        egg.ht()
    for label in egg_labels:
        label.clear()
        label.ht()

hide_eggs()

print("eggs loaded")