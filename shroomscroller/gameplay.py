from movement import movement

def gameplay(grid, terrain, moves):
    
    # unpack terrain coordinates

    traps, obstacle, goal = terrain[0], terrain[1], terrain[2]

    new_grid = grid

    for move in moves:
        new_grid = movement(new_grid, move, traps, obstacle, goal)