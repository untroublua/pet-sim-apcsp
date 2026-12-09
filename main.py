import turtle as trtl
from random import randint as rng
from time import sleep as wait # lol

screen = trtl.Screen()

print("Initializing...")
# init

eggs = ['Starter', 'Normal', 'Golden', 'Mystery', 'Rainbow', 'Diamond']
inventory = []

coins = 0
coinMulti = 1
coinsPerClick = 1

clicker = trtl.Turtle()
clicker.up()
clicker.ht()
clicker.speed(0)
clicker.shapesize(10,10,10)
clicker.shape("circle") #test

coins_display = trtl.Turtle()
coins_display.up()
coins_display.ht()
coins_display.speed(0)
coins_display.goto(-screen.window_width()/2 + 10,0)

shop_button = trtl.Turtle()
shop_button.up()
shop_button.speed(0)
shop_button.shape("square")
shop_button.shapesize(2,10)
shop_button.goto(-screen.window_width()/2 + 10, -20)

def display_main(x,y):
    clicker.st()
    # shop_button.ht()
def display_shop(x,y):
    # shop_button.st()
    clicker.ht()


def wait_for_hatch():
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

            # wait_for_hatch()
            # technically 50/50?
            if roll <= 50:
                print("You hatched a Dog.")
                # coins += 10
                inventory.append("Dog")
                coinMulti += 0.2
            else:
                print("You hatched a Cat.")
                # coins += 10
                inventory.append("Cat")
                coinMulti += 0.2
        elif eggID == 'Normal':
            coinsPerClick += 0.5
            print( "You Bought a Normal Egg! It contains a moderate amount of coins.")
        elif eggID == 'Golden':
            coinsPerClick += 2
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
def update_display():
    # global coins
    coins_display.clear()
    coins_display.write(f"coins: {int(coins)}", font=("Arial", 16, "normal"))
def addcoins():
    global coins
    coins += coinsPerClick * coinMulti
    update_display()

def clicked(x,y):
    print("Clicked at:", x, y)
    addcoins()


clicker.onclick(clicked)
shop_button.onclick(display_shop)

# display all ui
display_main()
update_display()
print("Loaded")



# boughto ;-; ;-; ;-; ;---------;


# the functions here are for the eggs

# open_egg('Starter')

screen.mainloop()
