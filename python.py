
def enterToContinue():
    input("\n<<<Press (Enter) to continue>>>\n")

def badEnding():
    print("You go home, and end up missing out because the shoes were actually on sale.\nYou lose")
def goodEnding():
    print("You bought your favorite shoes and are a baller.\n\tYou are officially a baller")
def mediocreEnding():
    print("You save your kmoney for future endeavors. \nYou saved money but are not a baller")
def stupidEnding():
    print("you fell asleep.\nYou lose")




def Salutations():              #function with no parameters
    print("Salutations")
def introduceTheGame(gameName):
    print(f"Welcome to Ben's awesome game")        #funtion with one parameter
Salutations()
introduceTheGame("the game")

def orderOfThings(first, middle, last):
    print(f"In a few seconds you will {first}, then you {middle}, finally you {last}")       #funtion with keywords and maybe multiple parameters

orderOfThings(last="will conclude your journey and be astounded at how awesome it was", middle="will go on a magical journey to buy shoes", first="be able to start the game")
enterToContinue()
listOfDirections = ['read', 'type y, yes, n, or no', 'press enter when prompted']    # for loop
for directions in listOfDirections:
    print(f'For this game you will have to {directions}')

while True:
    response = input("Type 'understand' to end loop/ (understand):")       #while loop with break
    if response.lower() == "understand": break
print("Start")

print("You are walking by a shoe shop. You see some shoes you really like in the window. You really want the shoes, but you only have $100 right now. Unless they are on sale, you will not be able to buy them")
goInStore = input("Do you go into the shop and risk getting let down? \n(y/n):")

if goInStore.casefold() == "n".casefold() or goInStore.casefold() == "no".casefold():
    print("You go home, and end up missing out because the shoes were actually on sale.")
    enterToContinue()
    badEnding()
elif goInStore.casefold() != "y".casefold() and goInStore.casefold() != "yes".casefold():
    print("zzzzzzzz.")
    enterToContinue()
    stupidEnding()
else:
    print("You think about if you want to actually buy the shoes and be a baller or not buy the shoes and save money")
    buyTheShoes = input("Do you buy the shoes? \n(y/n):")
    
    if buyTheShoes.casefold() == "n".casefold() or goInStore.casefold() == "no".casefold():
        print("You don't buy the shoes and you save your money")
        enterToContinue()
        mediocreEnding()

    if buyTheShoes.casefold() == "y".casefold() or buyTheShoes.casefold() == "yes".casefold():
        print("You buy the shoes")
        enterToContinue()
        goodEnding()
