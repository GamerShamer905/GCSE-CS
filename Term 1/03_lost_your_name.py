punctuation = [".","'",";",":",",","/","?","|","]","[","{","}","+","=","-","_","!","@","#","$","%","^","&","*","(",")"]
numbers = ["1","2","3","4","5","6","7","8","9","0"]
letters_used = []

boyandgirl = None
heandshe = None
himandher = None
hisandhers = None

creatures = {
    "A": "an anxious alligator hiding under a lily pad",
    "B": "a bouncy bear who could not sit still",
    "C": "a clumsy crocodile with a wobbly tooth",
    "D": "a dizzy dragon who had lost its way",
    "E": "an enormous elephant with a tiny umbrella",
    "F": "a friendly fox selling fresh figs",
    "G": "a grumpy goat stuck on a gate",
    "H": "a hungry hippo looking for a sandwich",
    "I": "an itchy iguana scratching its back on a tree",
    "J": "a jolly jellyfish juggling seashells",
    "K": "a kind kangaroo with a very full pouch",
    "L": "a lonely lion who wanted a friend",
    "M": "a mischievous monkey swinging from the moon",
    "N": "a nervous newt practising a song",
    "O": "an old owl who knew everything",
    "P": "a polite penguin carrying a parcel",
    "Q": "a quiet queen bee in a golden hive",
    "R": "a rusty robot looking for some oil",
    "S": "a sleepy snail on a very slow adventure",
    "T": "a tiny tiger with an enormous roar",
    "U": "an unusual unicorn with a purple horn",
    "V": "a very vain vulture admiring itself in a puddle",
    "W": "a wobbly walrus on roller skates",
    "X": "a xylophone-playing x-ray fish",
    "Y": "a yawning yak who needed a nap",
    "Z": "a zany zebra with spots instead of stripes",
}
def name_input():
    while True:
        punctuation_error = False
        empty_error = False    
        name = input("What is the child's name?: ")
        for letter in name:
            if letter in numbers or letter in punctuation:
                punctuation_error = True
            if " " == letter or not letter:
                empty_error = True
        if punctuation_error == True:
            print("Please type letters only")
        if empty_error == True:
            print("Please type one word, no spaces")
        if empty_error == False and punctuation_error == False:
            break
    return name

def gender_input():
    while True:
        gender = input("Input the child's gender (M) (F) (NB): ").upper()
        if gender == "M":
            break
        if gender == "F":
            break
        if gender == "NB":
            break
        else:
            print("Please enter only M, F, or NB")
    return gender

def age_input():
    while True:
        try:
            age = int(input("Input the child's age: "))
        except:
            print("Please input a valid number with no whitespaces")
        if age < 1 or age > 12:
            print("Please input an age from 1 - 12")
        if age > 0 and age < 13:   
            break
    return age

def letter_animal(letter, animal_dictionary, letters_used_list):
    if letter in letters_used_list:
        return animal_dictionary[letter], False
    else:
        letters_used_list.append(letter)
        return animal_dictionary[letter], True

def paragraph_write(first_time, letter, animal_dictionary, letters_used_list, heandshe, boyandgirl, himandher, hisandhers):
    letter_animal_tuple = letter_animal(letter, animal_dictionary, letters_used_list)
    if first_time == True:
        thingy = "First"
    if first_time == False:
        thingy = "Next"
    phrase = letter_animal_tuple[0]
    first_time_animal = letter_animal_tuple[1]
    if first_time_animal == True:
        print(f"{thingy}, {heandshe.lower()} met {phrase}.")
        print(f'"Hello!" it said "I think this belongs to you."')
        print(f"It gave {himandher.lower()} the letter {letter}.")
    if first_time_animal == False:
        print(f"{thingy}, {heandshe.lower()} met {phrase} - again!")
        print('"I found another one of your letters", it said.')
        print(f"It gave {himandher.lower()} the letter {letter}.")



name = name_input()
gender = gender_input()
age = age_input()

if gender == "M":
    boyandgirl = "Boy"
    heandshe = "He"
    himandher = "Him"
    hisandhers = "His"
if gender == "F":
    boyandgirl = "Girl"
    heandshe = "She"
    himandher = "Her"
    hisandhers = "Hers"
if gender == "NB":
    boyandgirl = "Child"
    heandshe = "They"
    himandher = "Their"
    hisandhers = "Theirs"

if age < 3:
    age_descriptor = "Tiny"
elif age < 5:
    age_descriptor = "Little"
elif age < 8:
    age_descriptor = "Big"
else:
    age_descriptor = "Brave"

letters = list(name.upper())
print("\n")
print(f"One morning a {age_descriptor.lower()} {boyandgirl.lower()}, woke up, and found that something was missing. {heandshe.lower()} had lost their name!")
print(f"{heandshe} looked under the floor, behind the couch, but it was nowhere to be seen!")
print(f"The {boyandgirl.lower()} was {age} years old, and {heandshe.lower()} set out on a big adventure to find it!")
print("")
for i in name:
    if i == name[0]:
        first_time = True
    else:
        first_time = False
    paragraph_write(first_time, i.upper(), creatures, letters_used, heandshe, boyandgirl, himandher, hisandhers)
    print("")

print(f"And then the {boyandgirl.lower()} basked in the beauty of the word")
print('')
print(f"{name.upper()}")
print('')
print(f"The {boyandgirl.lower()} wrote {himandher.lower()} name in {himandher.lower()} notebook, on the walls, even on {himandher.lower()} own skin, so {heandshe.lower()} would NEVER forget it again")
print(f"And on {name.upper()}'s next birthday, {heandshe.lower()} will be {age+1}!")