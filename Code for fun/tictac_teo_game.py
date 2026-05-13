# tictactoe.py
# Simple Tic-Tac-Toe game (2-player or vs CPU with minimax)
# Python 3.x

import math
import random

WIN_COMBINATIONS = [
    (0,1,2), (3,4,5), (6,7,8),  # rows
    (0,3,6), (1,4,7), (2,5,8),  # cols
    (0,4,8), (2,4,6)            # diagonals
]

def print_board(board):
    def cell(i):
        return board[i] if board[i] != ' ' else str(i+1)
    print()
    print(f" {cell(0)} | {cell(1)} | {cell(2)} ")
    print("---+---+---")
    print(f" {cell(3)} | {cell(4)} | {cell(5)} ")
    print("---+---+---")
    print(f" {cell(6)} | {cell(7)} | {cell(8)} ")
    print()

def check_winner(board):
    for a,b,c in WIN_COMBINATIONS:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    return None

def is_draw(board):
    return all(cell != ' ' for cell in board) and check_winner(board) is None

def available_moves(board):
    return [i for i, cell in enumerate(board) if cell == ' ']

def player_move(board, symbol):
    moves = available_moves(board)
    while True:
        try:
            choice = input(f"Player {symbol} - choose a position (1-9): ").strip()
            idx = int(choice) - 1
            if idx in moves:
                board[idx] = symbol
                break
            else:
                print("Invalid move. Pick an empty cell numbered 1-9.")
        except ValueError:
            print("Please enter a number from 1 to 9.")

# Minimax for optimal CPU
def minimax(board, depth, is_maximizing, cpu_sym, human_sym):
    winner = check_winner(board)
    if winner == cpu_sym:
        return 10 - depth
    elif winner == human_sym:
        return depth - 10
    elif is_draw(board):
        return 0

    if is_maximizing:
        best = -math.inf
        for move in available_moves(board):
            board[move] = cpu_sym
            score = minimax(board, depth+1, False, cpu_sym, human_sym)
            board[move] = ' '
            best = max(best, score)
        return best
    else:
        best = math.inf
        for move in available_moves(board):
            board[move] = human_sym
            score = minimax(board, depth+1, True, cpu_sym, human_sym)
            board[move] = ' '
            best = min(best, score)
        return best

def cpu_move(board, cpu_sym, human_sym, difficulty='hard'):
    moves = available_moves(board)
    if difficulty == 'easy':
        # Random move
        return random.choice(moves)
    # Hard (optimal)
    best_score = -math.inf
    best_move = None
    for move in moves:
        board[move] = cpu_sym
        score = minimax(board, 0, False, cpu_sym, human_sym)
        board[move] = ' '
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

def choose_mode():
    print("Choose mode:")
    print("1) Two players (local)")
    print("2) Single player vs CPU")
    while True:
        choice = input("Enter 1 or 2: ").strip()
        if choice in ('1','2'):
            return int(choice)
        print("Invalid. Enter 1 or 2.")

def choose_symbol():
    while True:
        s = input("Do you want to be X or O? (X goes first) ").strip().upper()
        if s in ('X','O'):
            return s
        print("Enter X or O.")

def choose_difficulty():
    print("CPU difficulty:")
    print("1) Easy (random)")
    print("2) Hard (optimal)")
    while True:
        c = input("Enter 1 or 2: ").strip()
        if c == '1':
            return 'easy'
        if c == '2':
            return 'hard'
        print("Enter 1 or 2.")

def main():
    print("=== Tic-Tac-Toe ===")
    mode = choose_mode()
    board = [' '] * 9

    if mode == 1:
        # Two players
        current = 'X'
        while True:
            print_board(board)
            player_move(board, current)
            winner = check_winner(board)
            if winner:
                print_board(board)
                print(f"Player {winner} wins! 🎉")
                break
            if is_draw(board):
                print_board(board)
                print("It's a draw.")
                break
            current = 'O' if current == 'X' else 'X'
    else:
        # Single player vs CPU
        human = choose_symbol()
        cpu = 'O' if human == 'X' else 'X'
        difficulty = choose_difficulty()
        current = 'X'  # X always goes first
        print(f"You are {human}. CPU is {cpu}. Difficulty: {difficulty}")
        while True:
            print_board(board)
            if current == human:
                player_move(board, human)
            else:
                print("CPU is thinking...")
                move = cpu_move(board, cpu, human, difficulty)
                board[move] = cpu
                print(f"CPU places {cpu} at position {move+1}.")
            winner = check_winner(board)
            if winner:
                print_board(board)
                if winner == human:
                    print("You win! 🎉")
                else:
                    print("CPU wins. Better luck next time.")
                break
            if is_draw(board):
                print_board(board)
                print("It's a draw.")
                break
            current = 'O' if current == 'X' else 'X'

    print("Game over. Thanks for playing!")

if __name__ == "__main__":
    main()
