# checks input

def input_validity(moves):
    valid_moves = ("W", "A", "S", "D", "X", "!", "H", "Q")
    
    input_validity = False
    
    for m in moves:
        if m.upper() in valid_moves:
            input_validity = True
        else:
            return False

    return input_validity

# checks move validity

def player_validation(move, grid):
    ...

def enemy_validation(move, grid):
    ...