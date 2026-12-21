"""Interactive Terminal CLI Tic-Tac-Toe game (2-player and AI modes)."""

import random
from typing import Optional

WINNING_LINES: tuple[tuple[int, int, int], ...] = (
    (0, 1, 2),  # Top row
    (3, 4, 5),  # Middle row
    (6, 7, 8),  # Bottom row
    (0, 3, 6),  # Left column
    (1, 4, 7),  # Middle column
    (2, 5, 8),  # Right column
    (0, 4, 8),  # Main diagonal
    (2, 4, 6),  # Anti-diagonal
)


def create_board() -> list[str]:
    """Return a fresh 3x3 board represented as 9 empty spaces."""
    return [" "] * 9


def format_board(board: list[str], show_positions: bool = True) -> str:
    """Render the board as a readable 3x3 grid.

    Empty cells display their 1-9 position number when ``show_positions`` is True.
    """
    cells = [
        str(idx + 1) if (cell == " " and show_positions) else cell
        for idx, cell in enumerate(board)
    ]
    rows = [
        f" {cells[0]} | {cells[1]} | {cells[2]} ",
        "---+---+---",
        f" {cells[3]} | {cells[4]} | {cells[5]} ",
        "---+---+---",
        f" {cells[6]} | {cells[7]} | {cells[8]} ",
    ]
    return "\n".join(rows)


def is_valid_move(board: list[str], position: int) -> bool:
    """Return True if ``position`` (1-9) is in range and the cell is empty."""
    return 1 <= position <= 9 and board[position - 1] == " "


def make_move(board: list[str], position: int, player: str) -> None:
    """Place ``player`` ('X' or 'O') at 1-based ``position``."""
    if player not in ("X", "O"):
        raise ValueError(f"Invalid player: {player!r}. Expected 'X' or 'O'.")
    if not is_valid_move(board, position):
        raise ValueError(f"Invalid move at position {position}.")
    board[position - 1] = player


def get_winning_line(board: list[str]) -> Optional[tuple[int, int, int]]:
    """Return the winning (a, b, c) cell indices if a player has won, otherwise None."""
    for a, b, c in WINNING_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return (a, b, c)
    return None


def check_winner(board: list[str]) -> Optional[str]:
    """Return 'X' or 'O' if a player has won, otherwise None."""
    line = get_winning_line(board)
    return board[line[0]] if line is not None else None


def is_draw(board: list[str]) -> bool:
    """Return True if all cells are filled and there is no winner."""
    return " " not in board and check_winner(board) is None


def get_available_moves(board: list[str]) -> list[int]:
    """Return all available 1-based cell positions on ``board``."""
    return [idx + 1 for idx, cell in enumerate(board) if cell == " "]


def _minimax(
    board: list[str],
    is_maximizing: bool,
    ai_player: str,
    human_player: str,
    depth: int,
) -> int:
    """Evaluate the board recursively using depth-adjusted Minimax."""
    winner = check_winner(board)
    if winner == ai_player:
        return 10 - depth
    if winner == human_player:
        return depth - 10
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -100
        for pos in get_available_moves(board):
            board[pos - 1] = ai_player
            score = _minimax(board, False, ai_player, human_player, depth + 1)
            board[pos - 1] = " "
            best_score = max(best_score, score)
        return best_score

    best_score = 100
    for pos in get_available_moves(board):
        board[pos - 1] = human_player
        score = _minimax(board, True, ai_player, human_player, depth + 1)
        board[pos - 1] = " "
        best_score = min(best_score, score)
    return best_score


def choose_ai_move(
    board: list[str],
    ai_player: str = "O",
    difficulty: str = "hard",
) -> int:
    """Choose a 1-based move for ``ai_player`` ('easy' random or 'hard' Minimax)."""
    if ai_player not in ("X", "O"):
        raise ValueError(f"Invalid AI player: {ai_player!r}. Expected 'X' or 'O'.")
    if difficulty not in ("easy", "hard"):
        raise ValueError(f"Invalid difficulty: {difficulty!r}. Expected 'easy' or 'hard'.")

    moves = get_available_moves(board)
    if not moves:
        raise ValueError("No available moves left on the board.")

    if difficulty == "easy":
        return random.choice(moves)

    if len(moves) == 9:
        return 5

    human_player = "O" if ai_player == "X" else "X"
    best_move = moves[0]
    best_score = -100

    for pos in moves:
        board[pos - 1] = ai_player
        score = _minimax(board, False, ai_player, human_player, 0)
        board[pos - 1] = " "
        if score > best_score:
            best_score = score
            best_move = pos

    return best_move


def prompt_move(board: list[str], player: str) -> int:
    """Prompt the current player until they enter a valid 1-9 move."""
    while True:
        raw = input(f"Player {player}, choose a cell (1-9): ").strip()
        if not raw.isdigit():
            print("Please enter a number between 1 and 9.")
            continue
        position = int(raw)
        if not is_valid_move(board, position):
            print("That cell is either out of range or already taken. Try again.")
            continue
        return position


def prompt_mode() -> str:
    """Prompt the user to choose 2-player, Easy AI, or Hard AI mode."""
    choices = {"1": "2p", "2": "easy", "3": "hard"}
    while True:
        print("\nSelect game mode:")
        print("  1. 2 Players (Local)")
        print("  2. vs AI (Easy)")
        print("  3. vs AI (Hard - Unbeatable)")
        raw = input("Enter choice (1-3): ").strip()
        if raw in choices:
            return choices[raw]
        print("Please enter 1, 2, or 3.")


def play_round(mode: str = "2p", ai_player: str = "O") -> Optional[str]:
    """Play a single round of Tic-Tac-Toe and return 'X', 'O', or None for a draw."""
    board = create_board()
    current_player = "X"

    while True:
        print()
        print(format_board(board))
        print()

        if mode != "2p" and current_player == ai_player:
            position = choose_ai_move(board, ai_player=ai_player, difficulty=mode)
            print(f"AI ({ai_player}) chooses cell {position}.")
        else:
            position = prompt_move(board, current_player)

        make_move(board, position, current_player)

        winner = check_winner(board)
        if winner is not None:
            print()
            print(format_board(board, show_positions=False))
            if mode != "2p" and winner == ai_player:
                print(f"\nAI ({winner}) wins!")
            else:
                print(f"\nPlayer {winner} wins!")
            return winner

        if is_draw(board):
            print()
            print(format_board(board, show_positions=False))
            print("\nIt's a draw!")
            return None

        current_player = "O" if current_player == "X" else "X"


def main() -> None:
    """Run the Tic-Tac-Toe CLI game loop with mode selection and scoreboard."""
    scores = {"X": 0, "O": 0, "Draws": 0}
    print("=== Tic-Tac-Toe (CLI) ===")

    try:
        mode = prompt_mode()
        while True:
            winner = play_round(mode=mode)
            if winner is None:
                scores["Draws"] += 1
            else:
                scores[winner] += 1

            print(
                f"Scoreboard — X: {scores['X']} | O: {scores['O']} | Draws: {scores['Draws']}"
            )
            again = input("\nPlay again? (y/n): ").strip().lower()
            if again not in ("y", "yes"):
                print("Thanks for playing!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nGame exited. Thanks for playing!")


if __name__ == "__main__":
    main()
