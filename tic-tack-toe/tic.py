
board=[1,2,3,4,5,6,7,8,9]
    
def user_turn(i,player):
    if(board[i-1]=='X'or board[i-1]=='O' ):
        print('please choose again')
    else:
        board[i-1]='X'
        return i
def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()
def user_input(player):
    while (True):
        p=int(input('Enter your position from 1-9 : '))
        pp=user_turn(p,player)
        if (pp is not None):
            player.append(pp)
            break
    
def comp_input(comp,player):
    k=random.randint(1,9)
    if((k in comp) or (k in player)):
        comp_input(comp,player)
    else:
        comp.append(k)
        board[k-1]='O'
def check_winner(symbol):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for combo in wins:
        if all(board[i] == symbol for i in combo):
            return True
    return False
import random
def game(board):
    player=[]
    comp=[]
    

    print_board()
    while(True):
        global z
        user_input(player)
        comp_input(comp,player)
        print_board()
        X=check_winner('X')
        O=check_winner('O')
        if(X):
            print('You win')
            break
        elif(O):
            print('Computer Won')
            break
        else:
            continue
    z=int(input('Press 2 to exit the game'))
z=int(input('Press 1 to play the game'))
if(z==1):
    while True:
        game(board)
        if(z==2):
            break







    








