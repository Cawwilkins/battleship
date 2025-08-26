"""
File: battleship.py
Author: Christian Wilkins
Date: 4/18/2024
Lab Section: 42
Email: cwilkin2@umbc.edu
Description: This program is a recreation of the boardgame battleship
"""


def run_game():
    """
    this function runs the entire game, players will set up fleets, secondary b    oards will be generated, shots will be fired and registered, and win condit    ions will be checked
    """
    #player 1 will place their fleet
    print("Player 1, prepare to place your fleet")
    player_1 = setup_board(10, 10)
    for lists in player_1:
        print(*lists) 
    place_ships(player_1)

    #player 2 places their fleet
    print("Player 2, prepare to place your fleet")
    player_2 = setup_board(10, 10)
    for lists in player_2:
        print(*lists)
    place_ships(player_2)
    p_one_hits = setup_board(10, 10)
    p_two_hits = setup_board(10, 10)
    turn = 0

    #to display active players board and their hits as well as register their s    #hots
    winner = False
    while winner == False:
        rows, columns, turn = display_boards(player_1, p_two_hits, turn)
        register_shot(player_2, p_two_hits, rows, columns)
        #this checks if a winner has been decided by checking each of the lists        #to see if any of the ships are left
        carrier_p_two = False
        battleship_p_two = False
        cruiser_p_two = False
        submarine_p_two = False
        destroyer_p_two = False
        for lists in player_2:
            if "Ca" in lists:
                carrier_p_two = True
            if "Ba" in lists:
                battleship_p_two = True
            if "Cr" in lists:
                cruiser_p_two = True
            if "Su" in lists:
                submarine_p_two = True
            if "De" in lists:
                destroyer_p_two = True
        #if none of the ships are in the list, a winner is declared
        if carrier_p_two == False and battleship_p_two == False and cruiser_p_two == False and submarine_p_two == False and destroyer_p_two == False:
            print("It took Player 1",turn,"turns to win!")
            winner = True

        rows, columns, turn = display_boards(player_2, p_one_hits, turn)
        register_shot(player_1, p_one_hits, rows, columns)
        carrier_p_one = False
        battleship_p_one = False
        cruiser_p_one = False
        submarine_p_one = False
        destroyer_p_one = False
        for lists in player_1:
            if "Ca" in lists:
                carrier_p_one = True
            if "Ba" in lists:
                battleship_p_one = True
            if "Cr" in lists:
                cruiser_p_one = True
            if "Su" in lists:
                submarine_p_one = True
            if "De" in lists:
                destroyer_p_one = True
        if carrier_p_one == False and battleship_p_one == False and cruiser_p_one == False and submarine_p_one == False and destroyer_p_one == False:
            print("It took Player 2",turn,"turns to win!")
            winner = True


def setup_board(x, y):
    """
    this function will set up a blank board based on the x, y values
    :param x: length of the number of columns
    :param y: length of the number of rows
    :return: blank grid of desired length
    """

    grid = []
    #the reason for the number line is so that the top row can have a label wit    #h its corresponding column number so the player can easily determine a loc    #ation
    num_line = [""]
    for i in range(x):
        num_line.append("  ")
        num_line.append(i)
    grid.append(num_line)

    for i in range(y):
        #so the first element of the list can be a number
        y = [i]
        y.append("")
        for i in range(x):
            y.append("  ")
            y.append("|")
        grid.append(y)
    return grid


def place_ships(player_board):
    """
    this function will take the player_board and insert the ships at the proper    location on the board
    :param player_board: takes the active 2-d list that corresponds to a player                         's board
    """

    #placing the Carrier
    coordinates = (input("Enter x y coordinates to place the Carrier: ").strip()).split()
    #to check if the user gave enough values
    while len((" ".join(coordinates)).split(" ")) < 2:
        print("Not enough values given, please try again")
        coordinates = (input("Enter x y coordinates to place the Carrier: ").strip()).split()
    x, y = (" ".join(coordinates)).split(" ")
    #the setup of the board is misleading, although the blank spaces seem to co    #rrespond with the coordinates, you also have to account for the first colu    #mn and row being numbers and the "|" also counting as positon on the board
    rows = int(y) + 1
    columns = int(x)*2 + 2
    ship_direction = input("Right or Down? (r or d) ")
    #checking if the ship direction is an actual direction
    while ship_direction != "r" and ship_direction != "d":
        print("Not a direction")
        ship_direction = input("Right or Down? (r or d) ")
    if ship_direction == "r":
        #to confirm that the ship will not be too big for the board at that pos        #ition
        while columns + 8 > len(player_board[1]):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Carrier: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Carrier: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ")
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "carrier", rows, columns, rows, columns+8, ship_direction)
    elif ship_direction == "d":
        #to confirm that the ship will not be too big for the board at that positon
        while rows + 4 > len(player_board):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Carrier: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Carrier: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ")
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "carrier", rows, columns, rows+4, columns, ship_direction)
    else:
        print("not a direction")

    #placing the Battleship
    coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
    while len((" ".join(coordinates)).split(" ")) < 2:
        print("Not enough values given, please try again")
        coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
    x, y = (" ".join(coordinates)).split(" ")
    rows = int(y) + 1
    columns = int(x)*2 + 2
    ship_direction = input("Right or Down? (r or d) ")
    while ship_direction != "r" and ship_direction != "d":
        print("Not a direction")
        ship_direction = input("Right or Down? (r or d) ")
    if ship_direction == "r":
        while columns + 6 > len(player_board[1]):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ")
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "battleship", rows, columns, rows, columns+6, ship_direction)
    elif ship_direction == "d":
        while rows + 3 > len(player_board):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ")
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "battleship", rows, columns, rows+3, columns, ship_direction)
    else:
        print("not a direction")

    #placing the Cruiser
    coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
    while len((" ".join(coordinates)).split(" ")) < 2:
        print("Not enough values given, please try again")
        coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
    x, y = (" ".join(coordinates)).split(" ")
    rows = int(y) + 1
    columns = int(x)*2 + 2
    ship_direction = input("Right or Down? (r or d) ")
    while ship_direction != "r" and ship_direction != "d":
        print("Not a direction")
        ship_direction = input("Right or Down? (r or d) ")
    if ship_direction == "r":
        while columns + 4 > len(player_board[1]):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ")
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "cruiser", rows, columns, rows, columns+4, ship_direction)
    elif ship_direction == "d":
        while rows + 2 > len(player_board):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ") 
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "cruiser", rows, columns, rows+2, columns, ship_direction)
    else:
        print("not a direction")

    #placing the Submarine
    coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
    while len((" ".join(coordinates)).split(" ")) < 2:
        print("Not enough values given, please try again")
        coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
    x, y = (" ".join(coordinates)).split(" ")
    rows = int(y) + 1
    columns = int(x)*2 + 2
    ship_direction = input("Right or Down? (r or d) ")
    while ship_direction != "r" and ship_direction != "d":
        print("Not a direction")
        ship_direction = input("Right or Down? (r or d) ")
    if ship_direction == "r":
        while columns + 4 > len(player_board[1]):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ") 
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "submarine", rows, columns, rows, columns+4, ship_direction)
    elif ship_direction == "d":
        while rows + 2 > len(player_board):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ") 
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "submarine", rows, columns, rows+2, columns, ship_direction)
    else:
        print("not a direction")

    #placing the Destroyer
    coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
    while len((" ".join(coordinates)).split(" ")) < 2:
        print("Not enough values given, please try again")
        coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
    x, y = (" ".join(coordinates)).split(" ")
    rows = int(y) + 1
    columns = int(x)*2 + 2
    ship_direction = input("Right or down? (r or d) ")
    while ship_direction != "r" and ship_direction != "d":
        print("Not a direction")
        ship_direction = input("Right or Down? (r or d) ")
    if ship_direction == "r":
        while columns + 2 > len(player_board[1]):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ")
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "destroyer", rows, columns, rows, columns+2, ship_direction)
    elif ship_direction == "d":
        while rows + 1 > len(player_board):
            print("Invalid positioning, please try again: ")
            coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
            while len((" ".join(coordinates)).split(" ")) < 2:
                print("Not enough values given, please try again")
                coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
            x, y = (" ".join(coordinates)).split(" ")
            rows = int(y) + 1
            columns = int(x)*2 + 2
        place_ship(player_board, "destroyer", rows, columns, rows+1, columns, ship_direction)
    else:
        print("not a direction")


def place_ship(grid, ship, start_rows, start_columns, end_rows, end_columns, direction):
    """
    this function will first check the direction, then ship, then based on the     direction it will compare the start row or column and the end row or column    and input the ship until the start row or column is equal to the end row or    column
    :param grid: the active player's grid
    :param ship: the specific ship that is being placed
    :param start_rows: the x coordinate of where the start of the ship will be                        placed
    :param start_columns: the y coordinate of where the start of the ship will                           be placed
    :param end_rows: the x coordinate of where the end of the ship will be put
    :param end_columns: y coordinate of where the end of the ship will be put
    :param direction: if the  ship will point right or down
    :return: prints the updated lists
    """

    if direction == "r":
        if ship == "carrier":
            #its moving right, the rows will stay the same but the columns
            #will increase, comparing the position of the start and end column
            #and increasing the start column with each new inserted part of the            #ship
            while start_columns < end_columns:
                grid[start_rows][start_columns] = 'Ca'
                start_columns = start_columns + 2
            grid[end_rows][end_columns] = "Ca"
        elif ship == "battleship":
            while grid[start_rows][start_columns] != "  " or grid[start_rows][start_columns+2] != "  " or grid[start_rows][start_columns+4] != "  " or grid[end_rows][end_columns] != "  ":
                print("Overlapping ship, please try again")
                coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
                while len((" ".join(coordinates)).split(" ")) < 2:
                    print("Not enough values given, please try again")
                    coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
                x, y = (" ".join(coordinates)).split(" ")
                start_rows = int(y) + 1
                start_columns = int(x)*2 + 2
                end_rows = start_rows
                end_columns = start_columns + 6
            while start_columns < end_columns:
                grid[start_rows][start_columns] = 'Ba'
                start_columns = start_columns + 2
            grid[end_rows][end_columns] = "Ba"
        elif ship == "cruiser":
            while grid[start_rows][start_columns] != "  " or grid[start_rows][start_columns+2] != "  " or grid[end_rows][end_columns] != "  ":
                print("Overlapping ship, please try again")
                coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
                while len((" ".join(coordinates)).split(" ")) < 2:
                    print("Not enough values given, please try again")
                    coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
                x, y = (" ".join(coordinates)).split(" ")
                start_rows = int(y) + 1
                start_columns = int(x)*2 + 2
                end_rows = start_rows
                end_columns = start_columns + 4
            while start_columns < end_columns:
                grid[start_rows][start_columns] = 'Cr'
                start_columns = start_columns + 2
            grid[end_rows][end_columns] = "Cr"
        elif ship == "submarine":
            while grid[start_rows][start_columns] != "  " or grid[start_rows][start_columns+2] != "  " or grid[end_rows][end_columns] != "  ":
                print("Overlapping ship, please try again")
                coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
                while len((" ".join(coordinates)).split(" ")) < 2:
                    print("Not enough values given, please try again")
                    coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
                x, y = (" ".join(coordinates)).split(" ")
                start_rows = int(y) + 1
                start_columns = int(x)*2 + 2
                end_rows = start_rows
                end_columns = start_columns + 4
            while start_columns < end_columns:
                grid[start_rows][start_columns] = 'Su'
                start_columns = start_columns + 2
            grid[end_rows][end_columns] = "Su"
        elif ship == "destroyer":
            while grid[start_rows][start_columns] != "  " or grid[end_rows][end_columns] != "  ":
                print("Overlapping ship, please try again")
                coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
                while len((" ".join(coordinates)).split(" ")) < 2:
                    print("Not enough values given, please try again")
                    coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
                x, y = (" ".join(coordinates)).split(" ")
                start_rows = int(y) + 1
                start_columns = int(x)*2 + 2
                end_rows = start_rows
                end_columns = start_columns + 2
            while start_columns < end_columns:
                grid[start_rows][start_columns] = 'De'
                start_columns = start_columns + 2
            grid[end_rows][end_columns] = "De"

    if direction == "d":
        if ship == "carrier":
            #since it is moving down, the columns will stay the same but rows
            #will increase, so comparing the position of the start and end rows
            #and increasing the start row with each new inserted piece of the              #ship
            while start_rows < end_rows:
                grid[start_rows][start_columns] = 'Ca'
                start_rows = start_rows + 1
            grid[end_rows][end_columns] = "Ca"
        elif ship == "battleship":
            while grid[start_rows][start_columns] != "  " or grid[start_rows+1][start_columns] != "  " or grid[start_rows+2][start_columns] != "  " or grid[end_rows][end_columns] != "  ":
                print("Overlapping ship, please try again")
                coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
                while len((" ".join(coordinates)).split(" ")) < 2:
                    print("Not enough values given, please try again")
                    coordinates = (input("Enter x y coordinates to place the Battleship: ").strip()).split()
                x, y = (" ".join(coordinates)).split(" ")
                start_rows = int(y) + 1
                start_columns = int(x)*2 + 2
                end_rows = start_rows + 3
                end_columns = start_columns
            while start_rows < end_rows:
                grid[start_rows][start_columns] = 'Ba'
                start_rows = start_rows + 1
            grid[end_rows][end_columns] = "Ba"
        elif ship == "cruiser":
            while grid[start_rows][start_columns] != "  " or grid[start_rows+1][start_columns] != "  " or grid[end_rows][end_columns] != "  ":
                print("Overlapping ship, please try again")
                coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
                while len((" ".join(coordinates)).split(" ")) < 2:
                    print("Not enough values given, please try again")
                    coordinates = (input("Enter x y coordinates to place the Cruiser: ").strip()).split()
                x, y = (" ".join(coordinates)).split(" ")
                start_rows = int(y) + 1
                start_columns = int(x)*2 + 2
                end_rows = start_rows + 2
                end_columns = start_columns
            while start_rows < end_rows:
                grid[start_rows][start_columns] = 'Cr'
                start_rows = start_rows + 1
            grid[end_rows][end_columns] = "Cr"
        elif ship == "submarine":
            while grid[start_rows][start_columns] != "  " or grid[start_rows+1][start_columns] != "  " or grid[end_rows][end_columns] != "  ":
                print("Overlapping ship, please try again")
                coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
                while len((" ".join(coordinates)).split(" ")) < 2:
                    print("Not enough values given, please try again")
                    coordinates = (input("Enter x y coordinates to place the Submarine: ").strip()).split()
                x, y = (" ".join(coordinates)).split(" ")
                start_rows = int(y) + 1
                start_columns = int(x)*2 + 2
                end_rows = start_rows + 2
                end_columns = start_columns
            while start_rows < end_rows:
                grid[start_rows][start_columns] = 'Su'
                start_rows = start_rows + 1
            grid[end_rows][end_columns] = "Su"
        elif ship == "destroyer":
            while grid[start_rows][start_columns] != "  " or grid[end_rows][end_columns] != "  ":
                print("Overlapping ship, please try again")
                coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
                while len((" ".join(coordinates)).split(" ")) < 2:
                    print("Not enough values given, please try again")
                    coordinates = (input("Enter x y coordinates to place the Destroyer: ").strip()).split()
                x, y = (" ".join(coordinates)).split(" ")
                start_rows = int(y) + 1
                start_columns = int(x)*2 + 2
                end_rows = start_rows + 1
                end_columns = start_columns
            while start_rows < end_rows:
                grid[start_rows][start_columns] = 'De'
                start_rows = start_rows + 1
            grid[end_rows][end_columns] = "De"
    #displaying the grid after the ship has been added  
    for lists in grid:
        print(*lists) 


def display_boards(active_board, hit_board, turn):
    """
    this function will display the boards next to each other and return the sho    t fired
    :param active_board: the curent player's board with all hits and misses
    :param hit_board: the other player's blanak board that shows hit and miss
    :param turn: the current turn number
    :return: the coordinates of the shot fired and the correct turn
    """
    #displaying active board and the hit board by their rows with a big space b    #etween both
    for i in range(11):
        print(*active_board[i],"       ",*hit_board[i])
    x, y = input("Enter x y coordinates to fire: ").split(" ")
    rows = int(y) + 1
    columns = int(x)*2 + 2
    turn += 1
    return rows, columns, turn


def register_shot(grid, hits, x, y):
    """
    this function will take the player's grid, their hits grid, and the coordin    ates of the shot and then check if the coordinates correspond to a ship on     the players board whether its a hit or a miss, the function will return a p    rint statement and change both boards to reflect either a hit or a miss
    :param grid: the player's grid
    :param hits: the player's hits grid
    :param x: the x-coordinate of the shot
    :param y: the y-coordinate of the shot
    :return: the updated grid and hits grid
    """
    
    #the first statement is to check if the shot was a miss
    if grid[x][y] == "  " or grid[x][y] == "|":
        print("This shot was a miss!")
        hits[x][y] = "MM"
        grid[x][y] = "MM"
    elif grid[x][y] == "Ca":
        print("You hit the Carrier")
        hits[x][y] = "HH"
        grid[x][y] = "HH"
    elif grid[x][y] == "Ba":
        print("You hit the Battleship")
        hits[x][y] = "HH"
        grid[x][y] = "HH"
    elif grid[x][y] == "Cr":
        print("You hit the Crusier")
        hits[x][y] = "HH"
        grid[x][y] = "HH"
    elif grid[x][y] == "Su":
        print("You hit the Submarine")
        hits[x][y] = "HH"
        grid[x][y] = "HH"
    elif grid[x][y] == "De":
        print("You hit the Destroyer")
        hits[x][y] = "HH"
        grid[x][y] = "HH"               
    return grid, hits


if __name__ == '__main__':
    #entire game is run from run_game()
    run_game()
