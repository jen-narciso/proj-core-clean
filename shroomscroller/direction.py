from gameplay import play

def direction(moves, new_game_data):
    
    global new_position
    
    moves = tuple(moves)
    new_position = [] # stores new game data and . . . 

    while len(moves) >= 1:
        for move in moves:
            new_position = movement(str(move[0]), new_game_data)
            moves = moves[1:]
    else:
        if len(moves) == 1:
            new_position = movement(str(move[0]), new_game_data)
            return new_position # . . . returns it to main once it is done
        elif len(moves) == 0:
            return "again"
        
def movement(move, new_game_data):

    valid_moves = ("W", "A", "S", "D", "!", "X", "H", "Q")
    
    if move.upper() in valid_moves:
        return play(move.upper(), new_game_data)
    else:
        print("\033[33mOops! " + f"{move}" + " isn't a valid move. Please check the controls and try again.\033[0m")
        return "again"