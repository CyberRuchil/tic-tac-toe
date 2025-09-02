from board import empty_board # imports ASCII art of empty board

def check_win_lose(player:int)->bool:
     '''
     This function takes player number as argument and checks whether any player has won the game or not based on the game rules. 

     Parameters
     ----------
        player : The player number of the player. Their are two players in these game player 1 and player 2.

     Returns
     -------
        Boolean Value - True or False. True if any player wins otherwise returns False.
     '''
     for i in range(1,4):
        pos = (i*3) - 2
        # Game Rules: Rules and condition to check if any player won or its a draw.
        if game_moves[pos] == game_moves[pos+1] == game_moves[pos+2] or game_moves[i] == game_moves[i+3] == game_moves[i+6] or game_moves[i] == game_moves[5] == game_moves[10-i]:
            print(f'Game Over. Player {player+1} Wins')
            return True
        elif len(moves)==9:
            print("Game Over. It's a Draw")
            return True
     return False

def game()->dict:
    '''
    This function returns a dictionary game_moves.

    Returns
    -------
    returns a dictionary
    '''
    while True:
        try:
            position = int(input('Enter a number from 1 to 9 to place your mark:'))
            if game_moves.get(position)== 'X' or game_moves.get(position)== 'O' and position in range(1,10):
                print('Box already filled. Choose another position')

            elif position not in range(1,10):
                raise ValueError # raise value error if number not in range 1 to 9
            
            else:
                game_moves[position] = players[i]
                moves.append(players[i])
                return game_moves
        except ValueError: # value error if input is not a number or if number is not between 1-9
            print("Input should be a number between 1 to 9 not anything else")
            

if __name__ == '__main__':

    print('Tic Tac Toe'.center(100,'*'))

    while True:
        try:
            choice = input('Enter X or O whichever side you want to choose: ').upper()
            if choice == 'X' or choice == 'O':
                player1 = 'X' if choice == 'X' else 'O'
                player2 = 'O' if choice == 'X' else 'X'
                break
            else:
                raise ValueError # raises a value error if input are not X or O
        except ValueError:
            print('Wrong Input. Choose either X or Y.')

    print(f'Player 1 is {player1}')
    print(f'Player 2 is {player2}')

    players = [player1 , player2]

    game_moves = {i+1:f'{i+1}' for i in range(9)} # dictionary which contains the moves the players made.
    moves = [] # empty list used to check if all positions are filled

    print(empty_board) # ASCII art

    is_game_on = True

    while is_game_on:
        for i in range(2):
            print(f"Player{i+1}'s Turn")
            m = game()
            print('\n'*20)
            print(f'''      
        {m[1]}  |  {m[2]}  |  {m[3]} 
        - - - - - - - - -
        {m[4]}  |  {m[5]}  |  {m[6]} 
        - - - - - - - - -
        {m[7]}  |  {m[8]}  |  {m[9]} 
        ''')
            # checks if any of the player won if they won stops the while loop and breaks out of the for loop
            if check_win_lose(i):
                is_game_on=False
                break
        