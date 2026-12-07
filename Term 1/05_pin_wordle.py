import random
position_and_colour = 0
colour = 0
is_play = True
duplicates_allowed = False
def choose_pins(num_of_pins):
    global duplicates_allowed
    colours = [0, 1, 2, 3, 4, 5, 6, 7]
    chosen_pins = []
    for i in range(num_of_pins):
        colour = random.choice(colours)
        chosen_pins.append(colour)
        if duplicates_allowed == False:
            colours.remove(colour)
    return chosen_pins

def guess(pin_amount):
        guessed_pins = []
        print("Your colours are Blue (1), Teal (2), Brown (3), Black (4), Pink (5), Purple (6), Red (7), Green (8)")
        print("The computer has randomly decided a list of pins")
        for i in range(pin_amount):
            pin_guess = int(input(f"Guess colour {i+1}: "))
            guessed_pins.append(pin_guess)
        return guessed_pins

def amount_correct(colours, pins):
    global position_and_colour
    global colour
    if colours[0] == pins[0]:
        position_and_colour += 1
    elif pins[0] in colours:
         colour += 1
    if colours[1] == pins[1]:
        position_and_colour += 1
    elif pins[1] in colours:
         colour += 1
    if colours[2] == pins[2]:
        position_and_colour += 1
    elif pins[2] in colours:
         colour += 1
    if colours[3] == pins[3]:
        position_and_colour += 1
    elif pins[3] in colours:
         colour += 1

def state_correct():
     global position_and_colour
     global colour
     print(f"You have {position_and_colour} pins in the right position, with the right colour, and {colour} pins in the right colour but the wrong position")







while True:
    amount_of_pins = int((input("Input a number of pins you want to guess between 4 and 6: ")))
    if amount_of_pins < 4 or amount_of_pins > 6:
        print("Invalid")
        continue
    duplicates = input("Do you want duplicates? (Y/N): ")
    if duplicates.upper() == "Y":
        duplicates_allowed = True
    if amount_of_pins <= 4 or amount_of_pins <= 6:
        break

pins = choose_pins(amount_of_pins)

while is_play:
    if position_and_colour == amount_of_pins:
        print("You got all of them!")
        break
    print(pins)
    guesses = guess(amount_of_pins)
    amount_correct(pins, guesses)
    state_correct()


