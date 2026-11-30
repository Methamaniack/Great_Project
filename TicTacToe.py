import random
#This is Tic Tac Toe with another player
Grid = None
bot = "O"
player = "X"
playerturn = True
bot = input("Type anything to play against a bot. If not, just press ENTER. ")
if bot != "":
    bot = input("Does the bot go first or last ? (1 or 2) ")
    if bot == "1":
        bot = "X"
        player = "O"
        playerturn = False
    elif bot == "2":
        bot = "O"
        player = "X"
        playerturn = True
squares0 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
squares1 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
squares2 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
squares3 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
squares4 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
squares5 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
squares6 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
squares7 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
squares8 = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
table = [squares0, squares1, squares2, squares3, squares4, squares5, squares6, squares7, squares8]

        
win = "no"
def showGrid():
    print(f"""______________________________________
 {squares0[0]} | {squares0[1]} | {squares0[2]} || {squares1[0]} | {squares1[1]} | {squares1[2]} || {squares2[0]} | {squares2[1]} | {squares2[2]}
 {squares0[3]} | {squares0[4]} | {squares0[5]} || {squares1[3]} | {squares1[4]} | {squares1[5]} || {squares2[3]} | {squares2[4]} | {squares2[5]}
 {squares0[6]} | {squares0[7]} | {squares0[8]} || {squares1[6]} | {squares1[7]} | {squares1[8]} || {squares2[6]} | {squares2[7]} | {squares2[8]}
======================================
 {squares3[0]} | {squares3[1]} | {squares3[2]} || {squares4[0]} | {squares4[1]} | {squares4[2]} || {squares5[0]} | {squares5[1]} | {squares5[2]}
 {squares3[3]} | {squares3[4]} | {squares3[5]} || {squares4[3]} | {squares4[4]} | {squares4[5]} || {squares5[3]} | {squares5[4]} | {squares5[5]}
 {squares3[6]} | {squares3[7]} | {squares3[8]} || {squares4[6]} | {squares4[7]} | {squares4[8]} || {squares5[6]} | {squares5[7]} | {squares5[8]}
======================================
 {squares6[0]} | {squares6[1]} | {squares6[2]} || {squares7[0]} | {squares7[1]} | {squares7[2]} || {squares8[0]} | {squares8[1]} | {squares8[2]}
 {squares6[3]} | {squares6[4]} | {squares6[5]} || {squares7[3]} | {squares7[4]} | {squares7[5]} || {squares8[3]} | {squares8[4]} | {squares8[5]}
 {squares6[6]} | {squares6[7]} | {squares6[8]} || {squares7[6]} | {squares7[7]} | {squares7[8]} || {squares8[6]} | {squares8[7]} | {squares8[8]}""")
       
while win == "no":
    if playerturn == True:
        if Grid == None:
            Grid = input("Select a grid : ")
            if not Grid.isnumeric():
                print("That input is invalid")
                Grid = None
                continue
            else:
                Grid = int(Grid) - 1
        else:
            print(f"You are playing in grid {Grid  + 1}")
        selected = input("Select a square : ")
        if not selected.isnumeric():
            print("That input is invalid")
            continue
        else:
            selected = int(selected) - 1
        if Grid == 0:
            index = 0
            for squares in table :
                for cell in squares0: 
                    if cell == " " and selected == index:
                        Grid = index
                        squares0[index] = player
                    index = index + 1
        elif Grid == 1:
            index = 0
            for squares in table :
                for cell in squares1:
                    if cell == " " and selected == index:
                        Grid = index
                        squares1[index] = player
                    index = index + 1
        elif Grid == 2:
            index = 0
            for squares in table :
                for cell in squares2: 
                    if cell == " " and selected == index:
                        Grid = index
                        squares2[index] = player
                    index = index + 1
        elif Grid == 3:
            index = 0
            for squares in table :
                for cell in squares3: 
                    if cell == " " and selected == index:
                        Grid = index
                        squares3[index] = player
                    index = index + 1
        elif Grid == 4:
            index = 0
            for squares in table :
                for cell in squares4: 
                    if cell == " " and selected == index:
                        Grid = index
                        squares4[index] = player
                    index = index + 1
        elif Grid == 5:
            index = 0
            for squares in table :
                for cell in squares5: 
                    if cell == " " and selected == index:
                        Grid = index
                        squares5[index] = player
                    index = index + 1
        elif Grid == 6:
            index = 0
            for squares in table :
                for cell in squares6:
                    if cell == " " and selected == index:
                        Grid = index
                        squares6[index] = player
                    index = index + 1
        elif Grid == 7:
            index = 0
            for squares in table :
                for cell in squares7: 
                    if cell == " " and selected == index:
                        Grid = index
                        squares7[index] = player
                    index = index + 1
        elif Grid == 8:
            index = 0
            for squares in table :
                for cell in squares8:
                    if cell == " " and selected == index:
                        Grid = index
                        squares8[index] = player
                    index = index + 1
        else:
            print("That input is invalid")
            continue
        showGrid()
#Checks for 3 in a row
    if squares[0] == player and squares[1] == player and squares[2] == player or squares[3] == player and squares[4] == player and squares[5] == player or squares[6] == player and squares[7] == player and squares[8] == player or squares[0] == player and squares[3] == player and squares[6] == player or squares[1] == player and squares[4] == player and squares[7] == player or squares[2] == player and squares[5] == player and squares[8] == player or squares[0] == player and squares[4] == player and squares[8] == player or squares[2] == player and squares[4] == player and squares[6] == player:
        win = player
        break
    if " " not in squares:
        win = False
        break
#Alternates players turn and verifies if bot is on
    if bot == "":
        if player == "X":
            player = "O"
        else:
            player = "X"
#    else:
#Analyzes wich square is unoccupied
#        randChoice = []
#        for index, square in enumerate(squares):
#            if square == " ":
#                randChoice.append(index)
#Will always go for a win if it has one
#        if (squares[2] == bot and squares[1] == bot or squares[4] == bot and squares[8] == bot or squares[3] == bot and squares[6] == bot) and squares[0] == " ":
#            squares[0] = bot
#        elif (squares[2] == bot and squares[0] == bot or squares[4] == bot and squares[7] == bot) and squares[1] == " ":
#            squares[1] = bot
#        elif (squares[1] == bot and squares[0] == bot or squares[4] == bot and squares[6] == bot or squares[5] == bot and squares[8] == bot) and squares[2] == " ":
#            squares[2] = bot
#        elif (squares[6] == bot and squares[0] == bot or squares[4] == bot and squares[5] == bot) and squares[3] == " ":
#            squares[3] = bot
#        elif (squares[8] == bot and squares[0] == bot or squares[1] == bot and squares[7] == bot or squares[2] == bot and squares[6] == bot or squares[3] == bot and squares[5] == bot) and squares[4] == " ":
#            squares[4] = bot
#        elif (squares[2] == bot and squares[8] == bot or squares[4] == bot and squares[3] == bot) and squares[5] == " ":
#            squares[5] = bot
#        elif (squares[3] == bot and squares[0] == bot or squares[4] == bot and squares[2] == bot or squares[7] == bot and squares[8] == bot) and squares[6] == " ":
#            squares[6] = bot
#        elif (squares[1] == bot and squares[4] == bot or squares[6] == bot and squares[8] == bot) and squares[7] == " ":
#            squares[7] = bot
#        elif (squares[0] == bot and squares[4] == bot or squares[2] == bot and squares[5] == bot or squares[6] == bot and squares[7] == bot) and squares[8] == " ":
#            squares[8] = bot
#If it has no win, it will look for threats and stop them
#        else:
#            if (squares[2] == player and squares[1] == player or squares[4] == player and squares[8] == player or squares[3] == player and squares[6] == player) and squares[0] == " ":
#                squares[0] = bot
#            elif (squares[2] == player and squares[0] == player or squares[4] == player and squares[7] == player) and squares[1] == " ":
#                squares[1] = bot
#            elif (squares[1] == player and squares[0] == player or squares[4] == player and squares[6] == player or squares[5] == player and squares[8] == player) and squares[2] == " ":
#                squares[2] = bot
#            elif (squares[6] == player and squares[0] == player or squares[4] == player and squares[5] == player) and squares[3] == " ":
#                squares[3] = bot
#            elif (squares[8] == player and squares[0] == player or squares[1] == player and squares[7] == player or squares[2] == player and squares[6] == player or squares[3] == player and squares[5] == player) and squares[4] == " ":
#                squares[4] = bot
#            elif (squares[2] == player and squares[8] == player or squares[4] == player and squares[3] == player) and squares[5] == " ":
#                squares[5] = bot
#            elif (squares[3] == player and squares[0] == player or squares[4] == player and squares[2] == player or squares[7] == player and squares[8] == player) and squares[6] == " ":
#                squares[6] = bot
#            elif (squares[1] == player and squares[4] == player or squares[6] == player and squares[8] == player) and squares[7] == " ":
#                squares[7] = bot
#           elif (squares[0] == player and squares[4] == player or squares[2] == player and squares[5] == player or squares[6] == player and squares[7] == player) and squares[8] == " ":
#               squares[8] = bot
#If there is no win or threat, the bot will select a random square
#           else:
#                botChoice = random.choice(randChoice)
#                squares[botChoice] = bot
#        showGrid()
#        if squares[0] == bot and squares[1] == bot and squares[2] == bot or squares[3] == bot and squares[4] == bot and squares[5] == bot or squares[6] == bot and squares[7] == bot and squares[8] == bot or squares[0] == bot and squares[3] == bot and squares[6] == bot or squares[1] == bot and squares[4] == bot and squares[7] == bot or squares[2] == bot and squares[5] == bot and squares[8] == bot or squares[0] == bot and squares[4] == bot and squares[8] == bot or squares[2] == bot and squares[4] == bot and squares[6] == bot:
#            win = bot
#            break
#        if " " not in squares:
#            win = False
#            break
#        playerturn = True

#End of game
if win == False:
    print("DRAW")
else:
    print(f"{win} WINS")

