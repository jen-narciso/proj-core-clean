from entitytracker import (player_tracker, enemy_tracker)
from validity import validity
from gridprinter import gridmover

# === BASE MOVEMENT FUNCTIONS ===

# ROWS
def vertical(move, entity): # (new move, previous coordinates) >> new coordinates for validation
    return (entity[0] + (move), entity[1])

# COLUMNS
def horizontal(move, entity):
    return (entity[0], entity[1] + (move))

# === PLAYER MOVEMENT ===

def player_movement(new_grid, move, enemy, traps, obstacles, goal):
    # takes in ONE player move >> checks game status >> process enemy movement >> checks game status (returns status, new_grid)
   
    player = player_tracker(new_grid)
    enemy_coord = enemy_tracker(new_grid, enemy)

    # 1. THE PLAYER MAKES A MOVE >> VALIDATE >> FINALIZE
    newc_player = move_made(move, player)

    if validity(player, newc_player, new_grid) == True: # checks height difference
        if newc_player in obstacles:
            return "ongoing", new_grid # no move
        elif newc_player in traps:
            return "lose", gridmover(new_grid, newc_player, player)
        elif newc_player == enemy_coord:
            return "lose", gridmover(new_grid, newc_player, player)
        elif newc_player == goal:
            return "win", gridmover(new_grid, newc_player, player)
        else:
            return "ongoing", gridmover(new_grid, newc_player, player)
    else:
        return "ongoing", new_grid # no move
    
def move_made(move, player):
    if move.upper() == "A":
        return horizontal(-1, player)
    elif move.upper() == "D":
        return horizontal(1, player)
    elif move.upper() == "W":
        return vertical(-1, player) # up one row
    elif move.upper() == "S":
        return vertical(1, player) # down one row

# === ENEMY MOVEMENT ===

def enemy_movement():
    ...