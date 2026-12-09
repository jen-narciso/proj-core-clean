from opening import opening
from gridmaker import gridmaker
from gridprinter import gridprinter
from copy import deepcopy
from status import (win, lose, quit, error, wait, restart)
from gridterrain import gridterrain
from validity import (input_validity)
from gameplay import gameplay
import os
import subprocess

# storage bin for all important variables

levels = ("level1.txt", "level2.txt", "level3.txt")
level_num = {
    1 : "Luigi",
    2 : "Jem",
    3 : "Mario"
    }
open = opening()
hint = ("Moving isn't always the best move. Sometimes, observing is.", "A man can't outrun a wild cat. Good thing he has the most powerful weapon there is, his mind.", "Every trial we face is a ghost from the past, returning in a different guise.")

# storage bin for all colors

green = "\033[32m"
reset = "\033[0m"

# === 1 === OPENING SPIEL

while True:
    command = input("Press ENTER to continue")
    try:
        print(next(open))
    except StopIteration:
        break

# === 2 === GAME PROPER (PER LEVEL)

def main(game_file, level, enemy, terrain):

    status = "ongoing"

    grid = gridmaker(game_file)

    while status == "ongoing":

        # === [ PLAYER'S VIEW ] ===

        print(green + "Level " + str(level) + " : " + enemy + reset)
        print(gridprinter(grid)) # prints grid
        move = input(green + "It's your turn! === " + reset)
       
        # === === === === === === ===

        input_val = input_validity(move)

        if input_val == "valid":
            status, grid = gameplay(grid, terrain, enemy[0], move)
            #
        elif input_val == "quit":
            print(quit())
            break
            #
        elif input_val == "hint":
            print(hint[level - 1])
            continue
            #
        elif input_val == "wait":
            print(wait())
            status, grid = gameplay(status, grid, terrain, enemy[0])
            #
        elif input_val == "restart":
            print(restart())
            return main(game_file, level, enemy, terrain)
            #
        else:
            print(error(move))
            continue

# === 3 === EVERY SINGLE LEVEL...I PRAY THAT MY CODE IS WORKING RIGHT...

for level in level_num:

    # saves immovable terrain objects

    terrain = gridterrain(levels[level - 1])

    main(levels[level - 1], level, level_num[level], terrain)

    # (str of file name to retrieve as game data, level no., enemy, terrain)

# ====== UI CLEANER
# Got it from the projectcore. Purpose is to clean the UI every recursion

def clear_screen():
    subprocess.run(["cmd", "/c", "cls"] if os.name == "nt" else ["clear"], check=False)