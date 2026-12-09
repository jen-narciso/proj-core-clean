from gridmaker import gridmaker

# immovable entities are kept in track of here.

def gridterrain(game_data):

    # preliminaries

    game_data = gridmaker(game_data)
    rows = int(game_data[0][0])

    # storage bins

    traps = []
    obstacle = []
    goal = ()

    # scanner yoohoo

    for (y, data_pack) in enumerate(game_data[(rows + 1):]):
        for (x, data) in enumerate(data_pack):
            if data == "^":
                traps.append((x, y))
            elif data == "#":
                obstacle.append((x, y))
            elif data == "G":
                goal = (x, y)

    return [traps, obstacle, goal]