def player_tracker(grid):

    rows = int(grid[0][0])

    for (y, data_pack) in enumerate(grid[(rows + 1):]):
        for (x, data) in enumerate(data_pack):
            if data == "+":
                return (x, y)

def enemy_tracker(grid):

    rows = int(grid[0][0])
    enemy = ("L", "J", "M")

    for (y, data_pack) in enumerate(grid[(rows + 1):]):
            for (x, data) in enumerate(data_pack):
                if data in enemy:
                    return (x, y)