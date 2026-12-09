# checks input validity

def input_validity(moves):
    valid_moves = ("W", "A", "S", "D")
    
    for m in moves:
        if m.upper() in valid_moves:
            return "valid"
        elif m.upper() == "Q":
            return "quit"
        elif m.upper() == "H":
            return "hint"
        elif m.upper() == "X":
            return "wait"
        elif m.upper() == "!":
            return "restart"

# checks move validity

def validity(player, newc_player, new_grid):
    (p_row, p_col) = player
    (n_row, n_col) = newc_player

    if ((int(new_grid[1 + p_row][p_col]) == int(new_grid[1 + n_row][n_col])) or
        (abs(int(new_grid[1 + p_row][p_col]) - int(new_grid[1 + n_row][n_col])) == 1) ):
        return True
    else:
        return False