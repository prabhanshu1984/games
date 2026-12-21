# Tic-Tac-Toe (Python CLI & Desktop UI)

A Tic-Tac-Toe game with **2-player local**, **AI (Easy)**, and **AI (Hard / Minimax)** modes, built while learning Antigravity.

## Files
- `tic_tac_toe.py` — Game logic, Easy/Hard AI (`choose_ai_move`), and interactive CLI
- `tic_tac_toe_gui.py` — Desktop GUI version built with Python's built-in Tkinter
- `test_tic_tac_toe.py` — Unit tests using Python's built-in `unittest`

## Prerequisites
If `python3` is not yet installed on macOS, install the Xcode Command Line Tools:

```bash
xcode-select --install
```

## Run the Desktop App (Tkinter)
```bash
python3 tic_tac_toe_gui.py
```

## Run the Terminal CLI Game
```bash
python3 tic_tac_toe.py
```

## Run the Tests
```bash
python3 -m unittest test_tic_tac_toe.py -v
```
