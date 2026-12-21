"""Desktop GUI for Tic-Tac-Toe (2-Player & AI modes) using Tkinter."""

import tkinter as tk
from tkinter import messagebox
from typing import Optional

from tic_tac_toe import (
    choose_ai_move,
    create_board,
    get_winning_line,
    is_draw,
    is_valid_move,
    make_move,
)

MODE_LABELS: dict[str, str] = {
    "2p": "2 Players",
    "easy": "AI (Easy)",
    "hard": "AI (Hard)",
}


def _make_tile_image(color: str, size: int = 84) -> tk.PhotoImage:
    """Create a solid-color PhotoImage for a board cell button."""
    img = tk.PhotoImage(width=size, height=size)
    img.put(color, to=(0, 0, size, size))
    return img


class TicTacToeApp:
    """Tkinter desktop window for 2-player and vs-AI Tic-Tac-Toe."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.root.resizable(False, False)
        self.root.configure(padx=16, pady=16)

        self.board = create_board()
        self.current_player = "X"
        self.mode = "2p"
        self.game_over = False
        self.ai_thinking = False
        self.scores = {"X": 0, "O": 0, "Draws": 0}
        self.buttons: list[tk.Button] = []
        self.mode_buttons: dict[str, tk.Button] = {}

        # Keep image references on self so Tkinter does not garbage-collect them.
        self.empty_img = _make_tile_image("#e5e7eb")
        self.x_img = _make_tile_image("#dc2626")
        self.o_img = _make_tile_image("#2563eb")
        self.x_win_img = _make_tile_image("#991b1b")
        self.o_win_img = _make_tile_image("#1e40af")

        self._build_ui()
        self._update_mode_buttons()
        self._update_status()

    def _build_ui(self) -> None:
        mode_frame = tk.Frame(self.root, pady=4)
        mode_frame.pack()

        for mode_key, label in MODE_LABELS.items():
            btn = tk.Button(
                mode_frame,
                text=label,
                font=("Helvetica", 11),
                command=lambda m=mode_key: self.set_mode(m),
            )
            btn.pack(side=tk.LEFT, padx=4)
            self.mode_buttons[mode_key] = btn

        # Use tk.Button for status/score so text renders reliably on macOS Tk 8.5.
        self.status_btn = tk.Button(
            self.root,
            text="",
            font=("Helvetica", 15, "bold"),
            relief=tk.FLAT,
            takefocus=0,
            command=lambda: None,
        )
        self.status_btn.pack(pady=(6, 4))

        self.score_btn = tk.Button(
            self.root,
            text=self._score_text(),
            font=("Helvetica", 12),
            relief=tk.FLAT,
            takefocus=0,
            command=lambda: None,
        )
        self.score_btn.pack(pady=(0, 8))

        grid_frame = tk.Frame(self.root, pady=6)
        grid_frame.pack()

        for idx in range(9):
            row, col = divmod(idx, 3)
            btn = tk.Button(
                grid_frame,
                text="",
                image=self.empty_img,
                compound=tk.CENTER,
                font=("Helvetica", 28, "bold"),
                fg="#111827",
                command=lambda pos=idx + 1: self.handle_click(pos),
            )
            btn.grid(row=row, column=col, padx=4, pady=4)
            self.buttons.append(btn)

        controls_frame = tk.Frame(self.root, pady=8)
        controls_frame.pack()

        tk.Button(
            controls_frame,
            text="New Round",
            font=("Helvetica", 12),
            width=12,
            command=self.reset_round,
        ).pack(side=tk.LEFT, padx=6)

        tk.Button(
            controls_frame,
            text="Reset Scores",
            font=("Helvetica", 12),
            width=12,
            command=self.reset_scores,
        ).pack(side=tk.LEFT, padx=6)

    def _score_text(self) -> str:
        o_label = "AI (O)" if self.mode != "2p" else "O"
        return (
            f"X: {self.scores['X']}   |   "
            f"{o_label}: {self.scores['O']}   |   "
            f"Draws: {self.scores['Draws']}"
        )

    def _update_mode_buttons(self) -> None:
        for mode_key, btn in self.mode_buttons.items():
            label = MODE_LABELS[mode_key]
            btn.config(text=f"[{label}]" if mode_key == self.mode else label)

    def _update_status(self, message: Optional[str] = None) -> None:
        if message is not None:
            text = message
        elif self.mode != "2p" and self.current_player == "O":
            text = "AI (O) is thinking..."
        else:
            text = f"Player {self.current_player}'s turn"
        self.status_btn.config(text=text)
        self.root.title(f"Tic-Tac-Toe — {text}")

    def _update_scores(self) -> None:
        self.score_btn.config(text=self._score_text())

    def set_mode(self, mode: str) -> None:
        """Switch between 2-player, Easy AI, and Hard AI modes."""
        if mode == self.mode:
            return
        self.mode = mode
        self._update_mode_buttons()
        self._update_scores()
        self.reset_round()

    def handle_click(self, position: int) -> None:
        """Handle a human click on cell ``position`` (1-9)."""
        if self.game_over or self.ai_thinking or not is_valid_move(self.board, position):
            return

        self._apply_move(position)

        if not self.game_over and self.mode != "2p" and self.current_player == "O":
            self.ai_thinking = True
            self._update_status()
            self.root.after(250, self._make_ai_move)

    def _make_ai_move(self) -> None:
        """Execute the AI's move after a brief delay."""
        if self.game_over or self.mode == "2p":
            self.ai_thinking = False
            return
        position = choose_ai_move(self.board, ai_player="O", difficulty=self.mode)
        self.ai_thinking = False
        self._apply_move(position)

    def _apply_move(self, position: int) -> None:
        """Place the current player's mark and check for win or draw."""
        make_move(self.board, position, self.current_player)
        btn = self.buttons[position - 1]
        tile_img = self.x_img if self.current_player == "X" else self.o_img
        btn.config(text=self.current_player, image=tile_img, fg="white")

        winning_line = get_winning_line(self.board)
        if winning_line is not None:
            self.game_over = True
            self.scores[self.current_player] += 1
            self._update_scores()
            win_img = self.x_win_img if self.current_player == "X" else self.o_win_img
            for win_idx in winning_line:
                self.buttons[win_idx].config(image=win_img)
            if self.mode != "2p" and self.current_player == "O":
                win_message = "AI (O) won the game!"
            else:
                win_message = f"Player {self.current_player} won the game!"
            self._update_status(win_message)
            self.root.update_idletasks()
            messagebox.showinfo("Game Over", win_message)
            return

        if is_draw(self.board):
            self.game_over = True
            self.scores["Draws"] += 1
            self._update_scores()
            draw_message = "It's a draw!"
            self._update_status(draw_message)
            self.root.update_idletasks()
            messagebox.showinfo("Game Over", draw_message)
            return

        self.current_player = "O" if self.current_player == "X" else "X"
        self._update_status()

    def reset_round(self) -> None:
        """Clear the board for a new round while keeping session scores."""
        self.board = create_board()
        self.current_player = "X"
        self.game_over = False
        self.ai_thinking = False
        for btn in self.buttons:
            btn.config(text="", image=self.empty_img, fg="#111827")
        self._update_status()

    def reset_scores(self) -> None:
        """Reset all scores and start a fresh round."""
        self.scores = {"X": 0, "O": 0, "Draws": 0}
        self._update_scores()
        self.reset_round()


def main() -> None:
    """Launch the Tic-Tac-Toe desktop application."""
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
