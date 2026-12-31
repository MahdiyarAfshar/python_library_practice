import random
import numpy as np
import customtkinter as ctk
from tkinter import messagebox


class TicTacToe:
    def __init__(self, size=3):
        self.size = size
        self.board = np.zeros((size, size), dtype=int)
        self.symbol = {0: "", 1: "X", -1: "O"}

    def get_empty_cells(self):
        return list(zip(*np.where(self.board == 0)))

    def make_move(self, row, col, player):
        if (row, col) in self.get_empty_cells():
            self.board[row, col] = player
            return True
        return False

    def check_winner(self):

        row_sums = self.board.sum(axis=1)
        col_sums = self.board.sum(axis=0)
        diag_sum = self.board.trace()
        anti_diag_sum = np.fliplr(self.board).trace()

        all_sum = np.concatenate([row_sums, col_sums, [diag_sum, anti_diag_sum]])

        if self.size in all_sum:
            return 1
        elif -self.size in all_sum:
            return -1
        elif len(self.get_empty_cells()) == 0:
            return 0

        return None

    def reset(self):
        self.board = np.zeros((self.size, self.size), dtype=int)


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class TICTACTOEGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("TIC-TAC-TOE")
        self.root.geometry("420x560")
        self.root.resizable(False, False)

        self.game = TicTacToe()
        self.current_turn = 1
        self.buttons = {}
        self.game_over = False

        self.create_widgets()

    def create_widgets(self):

        self.title_lable = ctk.CTkLabel(
            self.root, text="tictactoe", font=("Consolas", 24, "bold")
        )
        self.title_lable.pack(pady=(15, 5))

        self.mode_selector = ctk.CTkSegmentedButton(
            self.root,
            values=["2 player", "computer"],
            command=self.change_mode,
            font=("B NAZANIN", 14, "bold"),
        )
        self.mode_selector.set("play with computer")
        self.mode_selector.pack(pady=10)

        self.status_label = ctk.CTkLabel(
            self.root,
            text="your turn: X",
            font=("Consolas", 18, "bold"),
            text_color="#1f6aa5",
        )
        self.status_label.pack(pady=5)

        self.board_frame = ctk.CTkFrame(self.root, corner_radius=15)
        self.board_frame.pack(padx=20, pady=10)

        for r in range(3):
            for c in range(3):
                btn = ctk.CTkButton(
                    self.board_frame,
                    text="",
                    font=("consolas", 32, "bold"),
                    width=95,
                    height=95,
                    corner_radius=12,
                    fg_color="#3b3b3b",
                    command=lambda row=r, col=c: self.on_cell_click(row, col),
                )
                btn.grid(row=r, column=c, padx=6, pady=6)
                self.buttons[(r, c)] = btn

                self.reset_btn = ctk.CTkButton(
                    self.root,
                    text="reset",
                    font=("B NAZANIN", 16, "bold"),
                    fg_color="#c0392b",
                    hover_color="#a93226",
                    height=40,
                    command=self.reset_game,
                )
                self.reset_btn.pack(pady=15)

    def change_mode(self, mode):
        self.reset_game()

    def on_cell_click(self, row, col):
        if self.game_over:
            return

        if self.game.make_move(row, col, self.current_turn):
            self.update_btn(row, col, self.current_turn)

            if self.check_game_end():
                return

            self.current_turn *= -1
            mode = self.mode_selector.get()

            if mode == "2 player":
                next_player = "X" if self.current_turn == 1 else "O"
                color = "#1f6aa5" if self.current_turn == 1 else "#e67e22"
                self.status_label.configure(
                    text=f"turn:{next_player}", text_color=color
                )

            elif mode == "computer" and self.current_turn == -1:
                self.status_label.configure(text="thinking...", text_color="#e67e22")

                self.root.after(300, self.computer_move)

    def computer_move(self):
        if self.game_over:
            return

        empty_cell = self.game.get_empty_cells()
        if empty_cell:
            move = random.choice(empty_cell)
            self.game.make_move(move[0], move[1], -1)
            self.update_btn(move[0], move[1], -1)

            if not self.check_game_end():
                self.current_turn = 1
                self.status_label.configure(text="your turn: X", text_color="#1f6aa5")

    def update_btn(self, row, col, player):
        symbol = self.game.symbol[player]
        color = "#1f6aa5" if player == 1 else "#e67e22"
        self.buttons[(row, col)].configure(
            text=symbol, fg_color=color, hover_color=color
        )

    def check_game_end(self):
        winner = self.game.check_winner()
        mode = self.mode_selector.get()

        if winner is not None:
            self.game_over = True
            if winner == 1:
                msg = "X won" if mode == "2 player" else "you won"
                color = "#2ecc71"
            elif winner == -1:
                msg = "O won" if mode == "2 player" else "computer won"
                color = "#e74c3c"
            else:
                msg = "draw"
                color = "#f1c40f"

            self.status_label.configure(text=msg, text_color=color)
            messagebox.showinfo("end game", msg)
            return True
        return False

    def reset_game(self):
        self.game.reset()
        self.current_turn = 1
        self.game_over = False

        mode = self.mode_selector.get()
        text = "your turn" if mode == "computer" else "X turn"
        self.status_label.configure(text=text, text_color="#1f6aa5")

        for btn in self.buttons.values():
            btn.configure(text="", fg_color="#2b2b2b", hover_color="#3b3b3b")


if __name__ == "__main__":
    root = ctk.CTk()
    app = TICTACTOEGUI(root)
    root.mainloop()
