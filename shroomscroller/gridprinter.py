from gridmaker import gridmaker

def gridprinter(game_data):

    # game_data = gridmaker(game_data) # processes game data in a var (of the same name) in a format that this function understands
    
    # base building blocks in table
    row_a = "+-----"
    col_a = "| " 
    a = row_a * int(game_data[0][1]) + "+" # whole bar

    # number of ...
    r = int(game_data[0][0]) # rows
    c = int(game_data[0][1]) # columns

    game_grid = game_data[1:] # new var storing game data of the grid ONLY
    list_of_pairs = tuple(game_grid[i][j] + game_grid[i + r][j] for i in range(r) for j in range(c)) # height + entity
    new_list_of_pairs = tuple(pair.replace(".", "") for pair in list_of_pairs) # removing empty cells

    column = tuple(col_a + inside(pair) + " " for pair in new_list_of_pairs)
    cell = tuple(''.join(column[c*k : c*k+c]) for k in range(r))
    all_cells = tuple(w + '|' for w in cell)

    return f"{''.join(a + '\n' + cell + '\n' for cell in all_cells)}" + a

# organizes all pairs for printing

def inside(pair):
    if len(pair) == 2:           # two entities
        return str(pair[1]) + ":" + str(pair[0])
    elif len(pair) == 1:         # one entity
        return " " + str(pair[0]) + " "
    else:
        return "   "             # no entity

# changing raw grid for new grids (swapping!)

def gridmover(new_grid, p_entity, n_entity):

    row = int(new_grid[0][0]) + 1
    (rp_ent, cp_ent) = p_entity
    (rn_ent, cn_ent) = n_entity

    new_grid[row + rp_ent][cp_ent], new_grid[row + rn_ent][cn_ent] = new_grid[row + rn_ent][cn_ent], new_grid[row + rp_ent][cp_ent]
    
    return new_grid