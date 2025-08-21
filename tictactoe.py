import math


board = [" " for _ in range(9)]  


def print_board():
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print("| " + " | ".join(row) + " |")


def check_winner(b, player):
    win_states = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], 
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  
        [0, 4, 8], [2, 4, 6]              
    ]
    for state in win_states:
        if b[state[0]] == b[state[1]] == b[state[2]] == player:
            return True
    return False


def is_full(b):
    return " " not in b


def minimax(b, depth, is_maximizing):
   
    if check_winner(b, "O"):  
        return -1
    if check_winner(b, "X"): 
        return 1
    if is_full(b): 
        return 0

    if is_maximizing: 
        best_score = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, depth + 1, False)
                b[i] = " "
                best_score = max(best_score, score)
        return best_score

    else:  
        best_score = math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, depth + 1, True)
                b[i] = " "
                best_score = min(best_score, score)
        return best_score


def best_move():
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move


def play_game():
    print("Welcome to Tic Tac Toe! (You are O, AI is X)")
    print_board()

    while True:
        
        human_move = int(input("Enter your move (0-8): "))
        if board[human_move] != " ":
            print("Invalid move. Try again.")
            continue
        board[human_move] = "O"

        if check_winner(board, "O"):
            print_board()
            print("You win! 🎉")
            break
        if is_full(board):
            print_board()
            print("It's a draw!")
            break

        
        ai_move = best_move()
        board[ai_move] = "X"

        print_board()

        if check_winner(board, "X"):
            print("AI wins! 🤖")
            break
        if is_full(board):
            print("It's a draw!")
            break

  
play_game()
