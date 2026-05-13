import tkinter as tk
from tkinter import messagebox
import random
import math


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")

        self.mode = None          # "2P" or "CPU"
        self.human = "X"
        self.cpu = "O"

        self.create_mode_selection()

    # ------------------------------
    # MODE SELECTION SCREEN
    # ------------------------------
    def create_mode_selection(self):
        self.clear_window()

        label = tk.Label(self.root, text="Choose Game Mode", font=("Arial", 20, "bold"))
        label.pack(pady=20)

        btn_2P = tk.Button(
            self.root, text="2 Players (Local)", font=("Arial", 16),
            width=18, command=self.start_2p
        )
        btn_2P.pack(pady=10)

        btn_CPU = tk.Button(
            self.root, text="Play vs CPU", font=("Arial", 16),
            width=18, command=self.start_cpu
        )
        btn_CPU.pack(pady=10)

    # Start 2 player mode
    def start_2p(self):
        self.mode = "2P"
        self.start_game()

    # Start CPU mode
    def start_cpu(self):
        self.mode = "CPU"
        self.choose_symbol()

    # Ask user to be X or O
    def choose_symbol(self):
        self.clear_window()

        label = tk.Label(self.root, text="Choose your symbol", font=("Arial", 20, "bold"))
        label.pack(pady=20)

        btn_x = tk.Button(
            self.root, text="Play as X", font=("Arial", 16),
            width=18, command=lambda: self.set_symbol("X")
        )
        btn_x.pack(pady=10)

        btn_o = tk.Button(
            self.root, text="Play as O", font=("Arial", 16),
            width=18, command=lambda: self.set_symbol("O")
        )
        btn_o.pack(pady=10)

    def set_symbol(self, symbol):
        self.human = symbol
        self.cpu = "O" if symbol == "X" else "X"
        self.start_game()

    # ------------------------------
    # GAME BOARD UI
    # ------------------------------
    def start_game(self):
        self.clear_window()

        self.current_player = "X"  # X always starts
        self.board = [""] * 9
        self.buttons = []

        frame = tk.Frame(self.root)
        frame.pack()

        for i in range(9):
            btn = tk.Button(
                frame, text="", font=("Arial", 24, "bold"),
                width=5, height=2,
                command=lambda i=i: self.on_click(i)
            )
            btn.grid(row=i // 3, column=i % 3)
            self.buttons.append(btn)

        if self.mode == "CPU" and self.cpu == "X":
            self.cpu_turn()

    # ------------------------------
    # HANDLING CLICKS
    # ------------------------------
    def on_click(self, index):
        if self.board[index] != "":
            return

        # Human move
        if self.mode == "2P" or self.current_player == self.human:
            self.board[index] = self.current_player
            self.buttons[index].config(text=self.current_player)
            if self.check_end():
                return

            self.current_player = "O" if self.current_player == "X" else "X"

        # CPU move
        if self.mode == "CPU" and self.current_player == self.cpu:
            self.root.after(300, self.cpu_turn)

    # ------------------------------
    # CPU MOVE (Minimax)
    # ------------------------------
    def cpu_turn(self):
        move = self.best_move()
        self.board[move] = self.cpu
        self.buttons[move].config(text=self.cpu)

        if self.check_end():
            return

        self.current_player = self.human

    def best_move(self):
        best_score = -math.inf
        best_move = None

        for i in range(9):
            if self.board[i] == "":
                self.board[i] = self.cpu
                score = self.minimax(0, False)
                self.board[i] = ""
                if score > best_score:
                    best_score = score
                    best_move = i

        return best_move

    def minimax(self, depth, is_max):
        winner = self.get_winner()
        if winner == self.cpu:
            return 10 - depth
        if winner == self.human:
            return depth - 10
        if "" not in self.board:
            return 0

        if is_max:
            best = -math.inf
            for i in range(9):
                if self.board[i] == "":
                    self.board[i] = self.cpu
                    score = self.minimax(depth + 1, False)
                    self.board[i] = ""
                    best = max(best, score)
            return best
        else:
            best = math.inf
            for i in range(9):
                if self.board[i] == "":
                    self.board[i] = self.human
                    score = self.minimax(depth + 1, True)
                    self.board[i] = ""
                    best = min(best, score)
            return best

    # ------------------------------
    # CHECK END GAME
    # ------------------------------
    def check_end(self):
        winner = self.get_winner()
        if winner:
            messagebox.showinfo("Game Over", f"Player {winner} wins!")
            self.create_mode_selection()
            return True

        if "" not in self.board:
            messagebox.showinfo("Game Over", "It's a Draw!")
            self.create_mode_selection()
            return True

        return False

    def get_winner(self):
        win = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]
        for a,b,c in win:
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]
        return None

    # ------------------------------
    # UTILS
    # ------------------------------
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()


# ------------------------------
# RUN PROGRAM
# ------------------------------
root = tk.Tk()
game = TicTacToe(root)
root.mainloop()

