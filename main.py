import profile
from traceback import walk_tb
from turtle import Turtle, Screen
from random import randint as rng
from time import sleep as wait
from unittest import result # lol, bro live share is so trash

from prices import EGG_PRICES
from rarity import hatch, PET_STATS

screen = Screen()

print("Initializing...")
# init

currentMenu = "main" # main, shop, inventory

coins = 0
coinMulti = 1
coinsPerClick = 1

# add images
screen.addshape('cat.png')
screen.addshape('shop.gif')
screen.addshape('inventory.png')
screen.addshape('egg.png')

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
coins_display.goto(-screen.window_width()/2 + 10,0)

# shop ui
shop_button = Turtle()
shop_button.up()
shop_button.speed(0)
shop_button.shape('shop.gif')
shop_button.shapesize(2,10)
shop_button.goto(-screen.window_width()/2 + 60, -20)

# inventory ui
inventory_button = Turtle()
inventory_button.up()
inventory_button.speed(0)
inventory_button.shape('inventory.png')
inventory_button.shapesize(2,10)
inventory_button.goto(-screen.window_width()/2 + 110, -80)

# opening anim image
opening_img = Turtle()
opening_img.up()
opening_img.speed(0)
opening_img.shape("egg.png")
opening_img.ht()

#result text turtle
result_writer = Turtle()
result_writer.up()
result_writer.ht()

# load eggs
import eggs
# load inventory
import inventory

# UI
def update_coins_display(): # update the amount of coins you have
    coins_display.clear()
    coins_display.write(f"coins: {int(coins)}", font=("Arial", 16, "normal"))
def display_main(state: bool): #shows the main menu
    if state:
        clicker.st()
    else:
        clicker.ht()
def display_shop(state: bool): # shows the shop menu
    if state:
        eggs.show_eggs()
    else:
        eggs.hide_eggs()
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
    # update_coins_display()

    if currentMenu == "main":
        display_main(True)
        display_inventory(False)
        display_shop(False)
        display_buttons(True)
    elif currentMenu == "shop":
        display_main(False)
        display_inventory(False)
        display_shop(True)
        display_buttons(True)
    elif currentMenu == "inventory":
        display_main(False)
        display_inventory(True)
        display_shop(False)
        display_buttons(True)
    elif currentMenu == "none":
        # opening egg
        display_main(False)
        display_inventory(False)
        display_shop(False)
        display_buttons(False)

# Opening eggs
def wait_for_hatch(): # hatch reference?????? durrrrrrrr why am i working with this guy bro ;-; why am i working with u bru ;--------------;


    opening_img.st()
    for i in range(3):
        print("Hatching.")
        opening_img.goto(rng(0, 100) * i, rng(0, 100) * i)
        wait(0.3)
        print("Hatching..")
        opening_img.goto(rng(0, 100) * i, rng(0, 100) * i)
        wait(0.3)
        print("Hatching...")
        opening_img.goto(rng(0, 100) * i, rng(0, 100) * i)
        wait(0.6)

def open_egg(eggID: str):
    # global coins
    global coinMulti
    global coinsPerClick

    if eggID not in eggs.EGG_NAMES:
        # if invalid egg type (doesnt exist/not declared), we throw an error ValueError
        raise ValueError("Invalid egg ID")

    global currentMenu
    currentMenu = "none"
    update_display()

    wait_for_hatch()

    opening_img.ht()

    currentMenu = "shop"
    update_display()

    pet = hatch(eggID)
    inventory.inventory.append(pet)
    type, value, _ = PET_STATS[eggID][pet]

    result_str = f"You rolled a {pet}!"
    print(result_str)
    result_writer.write(result_str, font=("Arial", 50, "bold"))
    if type == "multi":
        coinMulti += value - 1
    elif type == "add":
        coinsPerClick += value

    wait(2)
    result_writer.clear()
for data in eggs.egg_turtles.items():
    id, turtles = data # unpacking tuples into these two variables, same below
    egg_turtle, label_turtle = turtles
    def egg_clicked(x, y, id=id):
        # bro this id definition is so dumb,
        # i have to declare the argument variable as the one saved outside lol
        # (atleast u can do this unlike in roblox)

        # price
        global coins
        price = EGG_PRICES[id]

        if coins >= price:
            # handle coins
            coins -= price
            update_coins_display()

            open_egg(id)
        else:
            print(f"Not enough coins.. {round(coins/price *100)}%")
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

# screen.tracer(0)

# clicker.goto(200,200)
def spin():
    # print("spinning")
    if currentMenu == "main":
        clicker.rt(30)
        clicker.forward(5)
    else:
        clicker.ht()

    # it calls itself over and over
    screen.ontimer(spin, 50)

# calls this function after this many milliseconds
screen.ontimer(spin, 50)

print("Loaded")

# boughto ;-; ;-; ;-; ;---------;


screen.mainloop()
