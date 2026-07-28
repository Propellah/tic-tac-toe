from random import randrange

board = [1, 2, 3,
         4, "X", 6,
         7, 8, 9]

def display_board(board):
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|   ", board[0], "   |   ",  board[1], "   |   ", board[2], "   |", sep="")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|   ", board[3], "   |   ",  board[4], "   |   ", board[5], "   |", sep="")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|   ", board[6], "   |   ",  board[7], "   |   ", board[8], "   |", sep="")
    print("|       |       |       |")
    print("+-------+-------+-------+")

print(board)

def enter_move(board):
    move = int(input("Enter your move(1-9): "))
    if move < 1 or move > 9:
        print("Invalid number. Enter a number within the range of 1-9")
        return enter_move(board)
    elif board[move-1] in ["X", "O"]:
        print("That position is already taken. Choose another")
        return enter_move(board)
    else:
        board[move-1] = "O"
        display_board(board)


def draw_move(board):
    i = randrange(1, 10)
    if board[i-1] in ["X", "O"]:
        return draw_move(board)
    else:
        board[i-1] = "X"
        display_board(board)
        

def check_winner(board, sign):
    if board[0] == sign and board[1] == sign and board[2] == sign:
        return True
    if board[3] == sign and board[4] == sign and board[5] == sign:
        return True 
    if board[6] == sign and board[7] == sign and board[8] == sign:
        return True
    if board[0] == sign and board[3] == sign and board[6] == sign:
        return True  
    if board[1] == sign and board[4] == sign and board[7] == sign:
        return True
    if board[2] == sign and board[5] == sign and board[8] == sign:
         return True
    if board[0] == sign and board[4] == sign and board[8] == sign:
        return True
    if board[2] == sign and board[4] == sign and board[6] == sign:
        return True
    return False     

def board_full(board):
    for num in board:
        if num in range(1, 10):
            return False
    return True

display_board(board)
while True:
    if board_full(board) == False:
        enter_move(board)
        if check_winner(board, "O"):
            print ("You Won!!!")
            break
        draw_move(board)
        if check_winner(board, "X"):
            print("You Lose!")
            break  
    else:
        print("Its A Draw!")
        break
    