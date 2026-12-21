# Games

A collection of small, self-contained games that anyone can clone, download, and play. Each game lives in its own folder under `projects/`.

## Games Catalog

| Game | Tech | Description | Play / Docs |
| --- | --- | --- | --- |
| **Tic-Tac-Toe** | Python (CLI & Tkinter) | 2-player local, Easy AI, and Hard (Minimax) AI modes | [projects/tic-tac-toe](projects/tic-tac-toe/README.md) |

## Repository Structure

```text
games/
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── projects/
    └── tic-tac-toe/
        ├── README.md
        ├── tic_tac_toe.py
        ├── tic_tac_toe_gui.py
        └── test_tic_tac_toe.py
```

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/prabhanshu1984/games.git
   cd games
   ```
2. Open any game folder under `projects/` and follow its `README.md` to run or test it. For example:
   ```bash
   cd projects/tic-tac-toe
   python3 tic_tac_toe_gui.py
   ```

## Contributing

Want to add a new game or improve an existing one? See [CONTRIBUTING.md](CONTRIBUTING.md) for the project structure conventions and checklist.

## License

This repository is licensed under the MIT License — see [LICENSE](LICENSE) for details.
