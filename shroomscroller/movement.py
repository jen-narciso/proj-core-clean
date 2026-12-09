from entitytracker import (player_tracker, enemy_tracker)

def movement(new_grid, move, traps, obstacle, goal):
    # takes in player move >> process enemy movement >> checks game status after! (returns status, new_grid)
    
    new_grid = new_grid
    player_tracker = player_tracker(new_grid)
    enemy_tracker = enemy_tracker(new_grid)

    if move.upper() == "A" or move.upper() == "D":
        status, new_grid = horizontal(move, new_grid)
    elif move.upper() == "W" or move.upper() == "S":
        status, new_grid = vertical(move, new_grid)

    return status, new_grid

def horizontal(move, new_grid):
    ...
    return "ongoing", new_grid

def vertical(move, new_grid):
    ...
    return "ongoing", new_grid