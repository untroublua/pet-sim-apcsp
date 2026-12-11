import turtle as trtl
from random import randint as rng
from time import sleep as wait # lol, bro live share is so trash 

screen = trtl.Screen()

print("Initializing...")
# init

currentMenu = "main" # main, shop, inventory
eggs = ['Starter', 'Normal', 'Golden', 'Mystery', 'Rainbow', 'Diamond']
inventory = [] # all the eggs, you mean pets? ye

coins = 0
coinMulti = 1
coinsPerClick = 1
screen.addshape('cat.gif')
screen.addshape('shop.gif')
clicker = trtl.Turtle()
clicker.up()
clicker.ht()
clicker.speed(0)
clicker.shapesize(8,8)
# clicker.shape('circle')
clicker.shape('cat.gif') #test
# creates the turtle image
coins_display = trtl.Turtle()
coins_display.up()
coins_display.ht()
coins_display.speed(0)
coins_display.goto(-screen.window_width()/2 + 10,0)

# shop ui
shop_button = trtl.Turtle()
shop_button.up()
shop_button.speed(0)
shop_button.shape('shop.gif')
shop_button.shapesize(2,10)
shop_button.goto(-screen.window_width()/2 + 10, -20)

def display_main(): #shows the main menu
    clicker.st()
    # shop_button.ht()
def display_shop(): # shows the shop menu
    # shop_button.st()
    clicker.ht()

def update_display():
    # update_coins_display()

    if currentMenu == "main":
        display_main()
    elif currentMenu == "shop":
        display_shop()
    elif currentMenu == "inventory":
        pass


def wait_for_hatch(): # hatch reference?????? durrrrrrrr why am i working with this guy bro ;-; why am i working with u bru ;--------------;
    for _ in range(5):
        print("Hatching.")
        wait(0.3)
        print("Hatching..")
        wait(0.3)
        print("Hatching...")
        wait(0.6)

def open_egg(eggID: str):
    # global coins
    global coinMulti
    global coinsPerClick
    if eggID not in eggs:
        # if invalid egg type (doesnt exist/not declared), we throw an error ValueError
        raise ValueError("Invalid egg ID")
    else:
        if eggID == 'Starter':
            print("You Bought a Starter Egg!")
            roll = rng(1, 100)

            wait_for_hatch()
            # imma make thi 75/25 ok say oki again im nuking this code 💀💀💀💀💀 WTF
            if roll <= 75:
                print("You hatched a Dog.")
                # coins += 10
                inventory.append("Dog")
                coinMulti += 0.2
            else:
                print("You hatched a Cat.")
                # coins += 10
                inventory.append("Cat")
                coinMulti += 0.6
        elif eggID == 'Normal':
            
            coinsPerClick += 1.2
            print( "You Bought a Normal Egg! It contains a moderate amount of coins.")
        elif eggID == 'Golden':
            coinsPerClick += 3.5
            print( "You Bought a Golden Egg! It contains a large amount of coins.")
        elif eggID == 'Mystery':
            coinsPerClick += 8
            print( "You Bought a Mystery Egg! It could contain anything!")
        elif eggID == 'Rainbow':
            coinsPerClick += 30
            print( "You Bought a Rainbow Egg! It contains a special item.")
        elif eggID == 'Diamond':
            coinsPerClick += 100
            print( "You Bought a Diamond Egg! It contains a rare and valuable item.")

def update_coins_display(): # update the amount of coins you have
    coins_display.clear()
    coins_display.write(f"coins: {int(coins)}", font=("Arial", 16, "normal"))

def addcoins(x,y): # add coins when you click, additional multipliers from the pet are also facore
    global coins
    coins += coinsPerClick * coinMulti
    update_coins_display()
clicker.onclick(addcoins) 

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

# display all ui
update_coins_display()
update_display()
print("Loaded")



# boughto ;-; ;-; ;-; ;---------;


# the functions here are for the eggs

# open_egg('Starter') - starter egg everyone gets

screen.mainloop()
