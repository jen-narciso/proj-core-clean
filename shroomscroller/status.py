# these includes all text prompts that will appear in the terminal during the game

def win():
    return "Nicely done!"

def lose():
    return "YOU LOSE! \nOh? Wrong move. You have died. You should have been more careful with your surroundings. \nRestarting the current level."

def restart():
    return "Are you sure you wanna restart? All your progress will be lost."

def quit():
    return "Are you sure you wanna quit?"

def wait():
    return "The enemy keeps on moving. What's next?"

def error(move):
    return "You typed in an invalid character " + str(move) + "." + "\nPlease retype again!"