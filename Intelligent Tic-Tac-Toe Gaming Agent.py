# Intelligent Tic-Tac-Toe Gaming Agent
# Using Minimax Algorithm with Alpha-Beta Pruning

import math

# Create board
board = [' ' for x in range(9)]

# Function to print board
def print_board(board):
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

# Check winner
def check_winner(board, player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],   # Rows
        [0,3,6], [1,4,7], [2,5,8],   # Columns
        [0,4,8], [2,4,6]             # Diagonals
    ]

    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False

# Check draw
def check_draw(board):
    return ' ' not in board

# Get available moves
def available_moves(board):
    moves = []
    for i in range(9):
        if board[i] == ' ':
            moves.append(i)
    return moves

# Minimax with Alpha-Beta Pruning
def minimax(board, depth, is_maximizing, alpha, beta):

    # AI wins
    if check_winner(board, 'O'):
        return 1

    # Human wins
    if check_winner(board, 'X'):
        return -1

    # Draw
    if check_draw(board):
        return 0

    # Maximizing player (AI)
    if is_maximizing:
        best_score = -math.inf

        for move in available_moves(board):
            board[move] = 'O'

            score = minimax(board, depth + 1, False, alpha, beta)

            board[move] = ' '

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            # Alpha-Beta Pruning
            if beta <= alpha:
                break

        return best_score

    # Minimizing player (Human)
    else:
        best_score = math.inf

        for move in available_moves(board):
            board[move] = 'X'

            score = minimax(board, depth + 1, True, alpha, beta)

            board[move] = ' '

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            # Alpha-Beta Pruning
            if beta <= alpha:
                break

        return best_score

# AI best move
def best_move(board):

    best_score = -math.inf
    move = -1

    for i in available_moves(board):

        board[i] = 'O'

        score = minimax(board, 0, False, -math.inf, math.inf)

        board[i] = ' '

        if score > best_score:
            best_score = score
            move = i

    return move

# Main Game Loop
def play_game():

    print("===== Intelligent Tic-Tac-Toe Agent =====")
    print("You are X")
    print("Computer is O")
    print("Enter positions from 1 to 9")
    print()

    print("Board Positions")
    print("1 | 2 | 3")
    print("--+---+--")
    print("4 | 5 | 6")
    print("--+---+--")
    print("7 | 8 | 9")

    while True:

        print_board(board)

        # Human Move
        try:
            user_move = int(input("Enter your move (1-9): ")) - 1

            if user_move < 0 or user_move > 8:
                print("Invalid Position!")
                continue

            if board[user_move] != ' ':
                print("Position already occupied!")
                continue

            board[user_move] = 'X'

        except:
            print("Enter valid number!")
            continue

        # Check human win
        if check_winner(board, 'X'):
            print_board(board)
            print("You Win!")
            break

        # Check draw
        if check_draw(board):
            print_board(board)
            print("Game Draw!")
            break

        # AI Move
        ai_move = best_move(board)
        board[ai_move] = 'O'

        print("Computer played at position:", ai_move + 1)

        # Check AI win
        if check_winner(board, 'O'):
            print_board(board)
            print("Computer Wins!")
            break

        # Check draw
        if check_draw(board):
            print_board(board)
            print("Game Draw!")
            break

# Run Game
play_game()