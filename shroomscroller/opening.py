def opening():

    #colors
    green = "\033[32m"
    reset = "\033[0m"
    
    lines = [
        
        "Welcome! This is Shroomscroller by Masciya Mahusci. A simple game project for CS 11.",
        
        "Before we start, here are the mechanics of the game!",
         
        "Shroomscroller consists of three levels, each with a different villain and difficulty. \nFinish a level to move on to a more difficult one",
        
        "Now, for the controls: \n\nW - up \nA - left \nS - down \nD - right \n\033[0m\033[34mX - wait \n! - reset \n\033[0m\033[31mQ - quits\n \033[0m \033[32m\nYou may enter several moves in one line, such as WWDW.",
        
        "Enjoy!"
         
        ]

    for line in lines:
        yield f"{green}{line}{reset}"