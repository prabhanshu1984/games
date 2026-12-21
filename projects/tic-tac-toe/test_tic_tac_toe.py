"""Unit tests for the Tic-Tac-Toe game logic."""

import unittest

from tic_tac_toe import (
    check_winner,
    choose_ai_move,
    create_board,
    format_board,
    is_draw,
    is_valid_move,
    make_move,
)


class TestTicTacToe(unittest.TestCase):
    def test_create_board(self) -> None:
        board = create_board()
        self.assertEqual(len(board), 9)
        self.assertTrue(all(cell == " " for cell in board))

    def test_valid_and_invalid_moves(self) -> None:
        board = create_board()
        self.assertTrue(is_valid_move(board, 1))
        self.assertTrue(is_valid_move(board, 9))
        self.assertFalse(is_valid_move(board, 0))
        self.assertFalse(is_valid_move(board, 10))

        make_move(board, 5, "X")
        self.assertEqual(board[4], "X")
        self.assertFalse(is_valid_move(board, 5))

        with self.assertRaises(ValueError):
            make_move(board, 5, "O")

        with self.assertRaises(ValueError):
            make_move(board, 1, "Z")

    def test_row_column_and_diagonal_wins(self) -> None:
        # Row win
        board = ["X", "X", "X", " ", "O", " ", "O", " ", " "]
        self.assertEqual(check_winner(board), "X")

        # Column win
        board = ["X", "O", " ", "X", "O", " ", " ", "O", "X"]
        self.assertEqual(check_winner(board), "O")

        # Diagonal win
        board = ["X", "O", " ", " ", "X", "O", " ", " ", "X"]
        self.assertEqual(check_winner(board), "X")

    def test_draw_detection(self) -> None:
        draw_board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        self.assertIsNone(check_winner(draw_board))
        self.assertTrue(is_draw(draw_board))

        in_progress = ["X", "O", " ", " ", " ", " ", " ", " ", " "]
        self.assertFalse(is_draw(in_progress))

    def test_format_board(self) -> None:
        board = create_board()
        make_move(board, 1, "X")
        rendered = format_board(board, show_positions=True)
        self.assertIn("X | 2 | 3", rendered)

    def test_easy_ai_chooses_valid_move(self) -> None:
        board = ["X", "O", "X", " ", "O", " ", " ", " ", " "]
        move = choose_ai_move(board, ai_player="O", difficulty="easy")
        self.assertTrue(is_valid_move(board, move))

    def test_hard_ai_takes_winning_move(self) -> None:
        board = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
        move = choose_ai_move(board, ai_player="O", difficulty="hard")
        self.assertEqual(move, 3)

    def test_hard_ai_blocks_opponent_win(self) -> None:
        board = ["X", "X", " ", " ", "O", " ", " ", " ", " "]
        move = choose_ai_move(board, ai_player="O", difficulty="hard")
        self.assertEqual(move, 3)

    def test_hard_ai_never_loses_against_hard_ai(self) -> None:
        board = create_board()
        player = "X"
        while check_winner(board) is None and not is_draw(board):
            move = choose_ai_move(board, ai_player=player, difficulty="hard")
            make_move(board, move, player)
            player = "O" if player == "X" else "X"
        self.assertIsNone(check_winner(board))
        self.assertTrue(is_draw(board))


if __name__ == "__main__":
    unittest.main()
