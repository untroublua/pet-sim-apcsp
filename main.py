from turtle import Turtle
from random import randint as rng
from time import sleep as wait # lol, bro live share is so trash

from fonts import BIG_FONT, MEDIUM_FONT

from message import message

from prices import EGG_PRICES
from rarity import hatch, PET_STATS
from screen import SCREEN

# load eggs
from eggs import EGG_TURTLES, EGG_NAMES, show_eggs, hide_eggs
# load inventory
import inventory


print("Initializing...")
# init

currentMenu = "main" # main, shop, inventory

coins = 0
coinMulti = 1
coinsPerClick = 1

clicker = Turtle()
clicker.up()
clicker.ht()
clicker.speed(0)
clicker.shapesize(8,8)
# clicker.shape('circle')
clicker.shape('cat.png') #test
# creates the turtle image
coins_display = Turtle()
coins_display.up()
coins_display.ht()
coins_display.speed(0)
coins_display.goto(-SCREEN.window_width()/2 + 10,0)

# shop ui
shop_button = Turtle()
shop_button.up()
shop_button.speed(0)
shop_button.shape('shop.gif')
shop_button.goto(-SCREEN.window_width()/2 + 60, -20)

# inventory ui
inventory_button = Turtle()
inventory_button.up()
inventory_button.speed(0)
inventory_button.shape('inventory.png')
inventory_button.goto(-SCREEN.window_width()/2 + 110, -80)

# opening anim image
opening_img = Turtle()
opening_img.up()
opening_img.speed(0)
opening_img.shape("egg.png")
opening_img.ht()

# result text
result_writer = Turtle()
result_writer.up()
result_writer.ht()
result_writer.setx(-40)


#status text turtle

# UI

# update the amount of coins you have
def update_coins_display():
    coins_display.clear()
    coins_display.write(f"coins: {int(coins)}", font=MEDIUM_FONT)

# this group of functions just toggles a menus visibility based on the bool u give it
def display_main(state: bool): #shows the main menu
    if state:
        clicker.st()
    else:
        clicker.ht()
def display_shop(state: bool): # shows the shop menu
    if state:
        show_eggs()
    else:
        hide_eggs()
def display_inventory(state: bool):
    if state:
        inventory.show_inventory()
    else:
        inventory.hide_inventory()
def display_buttons(state: bool):
    if state:
        shop_button.st()
        inventory_button.st()
    else:
        shop_button.ht()
        inventory_button.ht()

def update_display():
    # if the current menu is equal to that menu, it'll be true, and everything else is false
    display_main(currentMenu == "main")
    display_inventory(currentMenu == "inventory")
    display_shop(currentMenu == "shop")
    display_buttons(currentMenu != "none")

OPENING_ANIM_RANGE = 20
# Opening eggs
def hatch_anim(): # hatch reference?????? durrrrrrrr why am i working with this guy bro ;-; why am i working with u bru ;--------------;
    # show img
    opening_img.st()

    # shake the egg 30 times
    for i in range(30):
        # print("Hatching.")
        xOffset, yOffset = 0,0

        # every ten shakes we change the offset so the egg is shaking around a new pivot
        if i < 10:
            xOffset, yOffset = 0,0
        elif i < 20:
            xOffset, yOffset = 30, 70
        elif i < 30:
            xOffset, yOffset = -40, -140

        opening_img.goto(rng(-OPENING_ANIM_RANGE, OPENING_ANIM_RANGE) + xOffset, rng(-OPENING_ANIM_RANGE, OPENING_ANIM_RANGE) + yOffset)
        wait(0) # wait like a frame or smth? just so it isnt instant but it isnt slow
        # print("Hatching..")
        opening_img.goto(rng(-OPENING_ANIM_RANGE, OPENING_ANIM_RANGE) + xOffset, rng(-OPENING_ANIM_RANGE, OPENING_ANIM_RANGE) + yOffset)
        wait(0)
        # print("Hatching...")
        opening_img.goto(rng(-OPENING_ANIM_RANGE, OPENING_ANIM_RANGE) + xOffset, rng(-OPENING_ANIM_RANGE, OPENING_ANIM_RANGE) + yOffset)
        wait(0)

    opening_img.ht()

def open_egg(eggID: str):
    # global coins
    global coinMulti
    global coinsPerClick
    global currentMenu

    if eggID not in EGG_NAMES:
        # if invalid egg type (doesnt exist/not declared), we throw an error ValueError
        raise ValueError("Invalid egg ID")

    # hide all menus
    currentMenu = "none"
    update_display()

    # play hatch anim
    hatch_anim()


    # roll a pet from the egg
    pet = hatch(eggID)
    inventory.inventory.append(pet) # add the pet to the player's inv
    type, value, _ = PET_STATS[eggID][pet] # get the rolled pet's data

    # display what pet the player rolled
    result_str = f"You rolled a {pet}!"
    print(result_str)
    result_writer.write(result_str, align="center", font=BIG_FONT)
    if type == "multi":
        coinMulti += value - 1 # if the pet multiplies click value, we take out one because it adds multi
    elif type == "add":
        coinsPerClick += value # if the pet adds click value, we just add to the coinsPerClick

    # go back to shop
    currentMenu = "shop"
    update_display()

    # clear result text after 2 seconds and deactivate debounce
    def clear():
        result_writer.clear()
        global egg_open_debounce
        egg_open_debounce = False
    SCREEN.ontimer(clear, 2000)

# Egg opening cooldown to prevent queueing problems
egg_open_debounce = False

for data in EGG_TURTLES.items():
    id, turtles = data # unpacking tuples into these two variables, same below
    egg_turtle, label_turtle = turtles
    def egg_clicked(x, y, id=id):
        # debounce
        global egg_open_debounce
        if egg_open_debounce: return # we stop the function if the debounce is active
        egg_open_debounce = True
        # bro this id definition is so dumb,
        # i have to declare the argument variable as the one saved outside lol
        # (atleast u can do this unlike in roblox)

        # price
        global coins
        price = EGG_PRICES[id]

        if coins >= price:
            # take the price amt away from the coins
            coins -= price
            update_coins_display()

            open_egg(id)
        else:
            # warn the player that they dont have enough coins
            notenough = "Not enough coins"
            print(notenough)
            message(notenough)
            # global egg_open_debounce
            egg_open_debounce = False
    egg_turtle.onclick(egg_clicked)

# Events

def clicker_clicked(x,y): # add coins when you click, additional multipliers from the pet are also facore WHAT IS FACORE
    global coins
    coins += coinsPerClick * coinMulti
    update_coins_display()
clicker.onclick(clicker_clicked)

def shop_button_click(x,y):
    global currentMenu

    # setting the current menu state back and forth between main and shop and updating
    if currentMenu == "main" or currentMenu == "inventory":
        currentMenu = "shop"
    elif currentMenu == "shop":
        currentMenu = "main"
    update_display()
shop_button.onclick(shop_button_click)

def inventory_button_click(x,y):
    global currentMenu

    # setting the current menu state back and forth between main and shop and updating
    if currentMenu == "main" or currentMenu == "shop":
        currentMenu = "inventory"
    elif currentMenu == "inventory":
        currentMenu = "main"
    update_display()
inventory_button.onclick(inventory_button_click)

# display all ui
update_coins_display()
update_display()

# SCREEN.tracer(0)

# clicker.goto(200,200)
def spin():
    # print("spinning")
    if currentMenu == "main":
        clicker.rt(30)
        clicker.forward(5)
    else:
        clicker.ht()

    # it calls itself over and over
    SCREEN.ontimer(spin, 50)
SCREEN.ontimer(spin, 50) # calls this function after this many milliseconds

print("Loaded")
message("Game Loaded!\nClick the pet in the middle to gain coins!")

# boughto ;-; ;-; ;-; ;---------;


SCREEN.mainloop()
