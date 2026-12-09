from movement import (player_movement, enemy_movement)

def gameplay(grid, terrain, enemy, moves=" "): # returns FINAL status after all moves (or until round ends) + final grid
    
    # unpack terrain coordinates

    traps, obstacles, goal = terrain[0], terrain[1], terrain[2]
    new_grid = grid
    status = "ongoing"
    
    if moves == " ": # for wait button, enemy lang!
        status, new_grid = enemy_movement(status, new_grid, traps, obstacles)
    else:
        if status == "ongoing":
            for move in moves:
                status, new_grid = player_movement(new_grid, move, enemy, traps, obstacles, goal)
                # status, new_grid = enemy_movement(status, new_grid, traps, obstacles)
            return status, new_grid
        else:
            if status == "lose":
                return status, new_grid
            elif status == "win":
                return status, new_grid
