# Contributing

Thanks for your interest in contributing to this games collection! To keep the repository clean and easy to navigate, please follow these conventions when adding a new game.

## Adding a New Game

1. **Create a dedicated project folder** under `projects/` using lowercase `kebab-case`:
   ```text
   projects/<game-name>/
   ```
   Example: `projects/snake/`, `projects/connect-four/`.

2. **Keep the game self-contained**:
   - Place all source files, tests, assets, and dependency manifests (`requirements.txt`, `package.json`, etc.) inside `projects/<game-name>/`.
   - Avoid putting game-specific files in the repository root.

3. **Include a `README.md` inside your game folder** covering:
   - Short description of the game and features
   - Prerequisites / installation steps (if any)
   - How to run the game
   - How to run tests (if applicable)

4. **Update the root `README.md`**:
   - Add a row for your game in the **Games Catalog** table linking to `projects/<game-name>/README.md`.

5. **Verify before committing**:
   - Run your game and its unit tests from inside `projects/<game-name>/` to make sure everything works cleanly.
   - Ensure no temporary, cache, or OS files (like `__pycache__/` or `.DS_Store`) are tracked.
