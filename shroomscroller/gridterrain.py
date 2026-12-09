from gridmaker import gridmaker

# immovable entities are kept in track of here.

def gridterrain(game_data):

    # preliminaries

    game_data = gridmaker(game_data)
    rows = game_data[0][0]
    columns = game_data[0][1]

    # storage bins

    traps = []
    obstacle = []
    goal = []
    
    # scanner yoohoo
    
    for (y, data_pack) in enumerate(game_data[(rows + 1):]):
        for (x, data) in enumerate(data_pack):
            if data == "^":
                traps.append((x, y))
            elif data == "#":
                obstacle.append((x, y))
            elif data == "G":
                goal.append((x, y))

    return [traps, obstacle, goal]