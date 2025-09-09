import random
import math

# Vẽ bàn cờ
def print_board(board):
    for i in range(3):
        row = board[i*3:(i+1)*3]
        print(" | ".join([cell if cell != " " else " " for cell in row]))
        if i < 2:
            print("---------")
    print()

# Kiểm tra thắng
def check_winner(board, player):
    win_states = [
        [0,1,2],[3,4,5],[6,7,8],  # hàng
        [0,3,6],[1,4,7],[2,5,8],  # cột
        [0,4,8],[2,4,6]           # chéo
    ]
    return any(all(board[i] == player for i in state) for state in win_states)

# Kiểm tra hòa
def is_draw(board):
    return all(cell != " " for cell in board)

# Easy AI: random move
def easy_ai(board):
    return random.choice([i for i in range(9) if board[i] == " "])

# Minimax
def minimax(board, depth, is_maximizing):
    if check_winner(board, "O"):
        return 10 - depth
    if check_winner(board, "X"):
        return depth - 10
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, depth+1, False)
                board[i] = " "
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, depth+1, True)
                board[i] = " "
                best_score = min(best_score, score)
        return best_score

def best_move_minimax(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move

# Alpha-Beta
def minimax_ab(board, depth, alpha, beta, is_maximizing):
    if check_winner(board, "O"):
        return 10 - depth
    if check_winner(board, "X"):
        return depth - 10
    if is_draw(board):
        return 0

    if is_maximizing:
        max_eval = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                eval = minimax_ab(board, depth+1, alpha, beta, False)
                board[i] = " "
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
        return max_eval
    else:
        min_eval = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                eval = minimax_ab(board, depth+1, alpha, beta, True)
                board[i] = " "
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break
        return min_eval

def best_move_alpha_beta(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax_ab(board, 0, -math.inf, math.inf, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move

# Game loop
def play_game(ai_type):
    board = [" "] * 9
    print_board(board)

    while True:
        # Người chơi đi
        move = int(input("Nhập số ô (1-9): ")) - 1
        if board[move] != " ":
            print("Ô đã có, chọn lại!")
            continue
        board[move] = "X"
        print_board(board)

        if check_winner(board, "X"):
            print("Bạn thắng!")
            break
        if is_draw(board):
            print("Hòa!")
            break

        # AI đi
        if ai_type == "easy":
            ai_move = easy_ai(board)
        elif ai_type == "minimax":
            ai_move = best_move_minimax(board)
        else:
            ai_move = best_move_alpha_beta(board)

        board[ai_move] = "O"
        print("AI đánh vào ô", ai_move+1)
        print_board(board)

        if check_winner(board, "O"):
            print("AI thắng!")
            break
        if is_draw(board):
            print("Hòa!")
            break

if __name__ == "__main__":
    print("Chọn AI:")
    print("1. Easy AI")
    print("2. Minimax")
    print("3. Alpha-Beta")
    choice = input("Nhập 1-3: ")

    if choice == "1":
        play_game("easy")
    elif choice == "2":
        play_game("minimax")
    else:
        play_game("alpha")
