def player_tracker(grid):

    for (y, data_pack) in enumerate(grid[(grid[0][0] + 1):]):
        for (x, data) in data_pack:
            if data == "+":
                return (x, y)

def enemy_tracker(grid):

    enemy = ("L", "J", "M")
    
    for (y, data_pack) in enumerate(grid[(grid[0][0] + 1):]):
            for (x, data) in data_pack:
                if data in enemy:
                    return (x, y)