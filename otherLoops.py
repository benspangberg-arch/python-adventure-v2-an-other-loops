

def enterToContinue():
    input("\n<<<Press (Enter) to continue>>>\n")


listOfColors = ['green', 'blue', 'red']
listOfCars = ['Lamborghini', 'Ferrari', 'Mclaren']
for thisColor in listOfColors:
    for thisCar in listOfCars:
        print(f"OMG, did you see that {thisColor} {thisCar}, it was one of the coolest cars I've ever seen.")

print("Try to guess which number will not be shown between the range 0-1")
guessNumber = input("What number will not be shown? \n(0/1):")

if guessNumber.casefold() == "1".casefold():
    print("Let's see.")
    enterToContinue()

    enterToContinue()
if guessNumber.casefold() == "0".casefold():
    print("Let's see.")
    enterToContinue()


for n in range(1):
    if n == 1:
        continue
    print(n)

enterToContinue()

print("If you chose 1, you are correct and win!!!! If you didn't, you lose ¯\_(ツ)_/¯")



