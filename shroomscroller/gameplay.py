from loc_finder import (loc_finder_g, loc_finder_p, loc_finder_v) # We just didnt at first that we can write a<=b<=c, so we wrote each condition that needs to be satisfied
from villain_movement import villain_moves

def play(move, file):
    P = loc_finder_p(file)
    G = loc_finder_g(file)
    V = loc_finder_v(file)
    r = int(file[0][0]) #rows
    c = int(file[0][1]) #columns

    # ============= UP

    if move == "W":
        #print(P,V,G) used for some verification
        if "." in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            file[P[0]-1][P[1]] = "+"
            file[P[0]][P[1]] = "."
            if V[1] == "M":
                file = villain_moves(file, "M")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^M":
                    return file
                else:
                    file = villain_moves(file, "M")
                    return file
            elif V[1] == "^M":
                return file
            elif V[1] == "J":
                file = villain_moves(file, "J")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^J":
                    return file
                else:
                    file = villain_moves(file, "J")
                    return file
            elif V[1] == "^J":
                return file
            elif V[1] == "L":
                file = villain_moves(file, "L")
                return file
            elif V[1] == "^L":
                return file
            else:
                return file
        elif "G" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            return "finished"
        elif "M" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            if "^" not in file[P[0]-1][P[1]]: 
                return "talo"
            else:
                return "ulit"
        elif "J" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            if "^" not in file[P[0]-1][P[1]]: 
                return "talo"
            else:
                return "ulit"
        elif "L" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            if "^" not in file[P[0]-1][P[1]]: 
                return "talo"
            else:
                return "ulit"
        elif "^" in file[P[0]-1][P[1]] and (int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])+1 or int(file[P[0]-1-r][P[1]])==int(file[P[0]-r][P[1]])-1 or int(file[P[0]-1-r][P[1]]) == int(file[P[0]-r][P[1]])):
            return "talo"
        else:
            return "ulit"

    # ============= LEFT

    elif move == "A":
        if "." in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            file[P[0]][P[1]-1] = "+"
            file[P[0]][P[1]] = "."
            if V[1] == "M":
                file = villain_moves(file, "M")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^M":
                    return file
                else:
                    file = villain_moves(file, "M")
                    return file
            elif V[1] == "J":
                file = villain_moves(file, "J")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^J":
                    return file
                else:
                    file = villain_moves(file, "J")
                    return file
            elif V[1] == "L":
                file = villain_moves(file, "L")
                return file
            else:
                return file
        elif "G" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            return "finished"
        elif "M" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            if "^" not in file[P[0]][max(P[1]-1,0)]:
                return "talo"
            else:
                return "ulit"
        elif "J" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            if "^" not in file[P[0]][max(P[1]-1,0)]:
                return "talo"
            else:
                return "ulit"
        elif "L" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            if "^" not in file[P[0]][max(P[1]-1,0)]:
                return "talo"
            else:
                return "ulit"
        elif "^" in file[P[0]][max(P[1]-1,0)] and (int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])+1 or int(file[P[0]-r][max(P[1]-1,0)])==int(file[P[0]-r][max(P[1],0)])-1 or int(file[P[0]-r][max(P[1]-1,0)]) == int(file[P[0]-r][max(P[1],0)])):
            return "talo"
        else:
            return "ulit"

    # ============= DOWN

    elif move == "S":
        if "." in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            file[P[0]+1][P[1]] = "+"
            file[P[0]][P[1]] = "."
            if V[1] == "M":
                file = villain_moves(file, "M")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^M":
                    return file
                else:
                    file = villain_moves(file, "M")
                    return file
            elif V[1] == "J":
                file = villain_moves(file, "J")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^J":
                    return file
                else:
                    file = villain_moves(file, "J")
                    return file
            elif V[1] == "L":
                file = villain_moves(file, "L")
                return file
            else:
                return file
        elif "G" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            return "finished"
        elif "M" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            if "^" not in file[min(P[0]+1,2*r)][P[1]]:
                return "talo"
            else:
                "ulit"
        elif "J" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            if "^" not in file[min(P[0]+1,2*r)][P[1]]:
                return "talo"
            else:
                "ulit"
        elif "L" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            if "^" not in file[min(P[0]+1,2*r)][P[1]]:
                return "talo"
            else:
                "ulit"
        elif "^" in file[min(P[0]+1,2*r)][P[1]] and (int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])+1 or int(file[min(P[0]+1,2*r)-r][P[1]])==int(file[min(P[0],2*r)-r][P[1]])-1 or int(file[min(P[0]+1-r,2*r)][P[1]])==int(file[min(P[0]-r,2*r)][P[1]])):
            return "talo"
        else:
            return "ulit"

    # ============= RIGHT

    elif move == "D":
        if "." in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            file[P[0]][P[1]+1] = "+"
            file[P[0]][P[1]] = "."
            if V[1] == "M":
                file = villain_moves(file, "M")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^M":
                    return file
                else:
                    file = villain_moves(file, "M")
                    return file
            elif V[1] == "J":
                file = villain_moves(file, "J")
                if file == "talo":
                    return file
                elif loc_finder_v(file)[1] == "^J":
                    return file
                else:
                    file = villain_moves(file, "J")
                    return file
            elif V[1] == "L":
                file = villain_moves(file, "L")
                return file
            else:
                return file
        elif "G" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            return "finished"
        elif "M" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            if "^" not in file[P[0]][min(P[1]+1,c-1)]:
                return "talo"
            else:
                return "ulit"
        elif "J" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            if "^" not in file[P[0]][min(P[1]+1,c-1)]:
                return "talo"
            else:
                return "ulit"
        elif "L" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            if "^" not in file[P[0]][min(P[1]+1,c-1)]:
                return "talo"
            else:
                return "ulit"
        elif "^" in file[P[0]][min(P[1]+1,c-1)] and (int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])+1 or int(file[P[0]-r][min(P[1]+1,c-1)])==int(file[P[0]-r][min(P[1],c-1)])-1 or int(file[P[0]-r][min(P[1]+1,c-1)]) == int(file[P[0]-r][min(P[1],c-1)])):
            return "talo"
        else:
            return "ulit"

    # ============= NON-WASD

    elif move == "!":
        return "restart"
    elif move == "Q":
        return "quit"
    elif move == "X":
        if V[1] == "M":
            file = villain_moves(file, "M")
            if file == "talo":
                return file
            elif loc_finder_v(file)[1] == "^M":
                    return file
            else:
                file = villain_moves(file, "M")
                return file
        elif V[1] == "J":
            file = villain_moves(file, "J")
            if file == "talo":
                return file
            elif loc_finder_v(file)[1] == "^J":
                    return file
            else:
                file = villain_moves(file, "J")
                return file
        elif V[1] == "L":
            file = villain_moves(file, "L")
            return file
        else:
            return file
    elif move == "H":
        return "hint"