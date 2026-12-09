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

def player_validation(move, grid):
    ...

def enemy_validation(move, grid):
    ...