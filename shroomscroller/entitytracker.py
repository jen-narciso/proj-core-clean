def player_tracker(grid):

    rows = int(grid[0][0])

    for (y, data_pack) in enumerate(grid[(rows + 1):]):
        for (x, data) in enumerate(data_pack):
            if data == "+":
                return (y, x) # (x, y) written as (y, x) to correspond with how python reads grid coords (row first)

def enemy_tracker(grid, enemy):

    rows = int(grid[0][0])

    for (y, data_pack) in enumerate(grid[(rows + 1):]):
            for (x, data) in enumerate(data_pack):
                if data == enemy:
                    return (y, x)