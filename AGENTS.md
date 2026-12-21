# Agent Rules

## Git & Branching Policy

- **No direct commits to `main`**: Never commit changes directly to the `main` branch.
- **No direct pushes to `main`**: Never push directly to `origin/main`.
- **Feature branches & Pull Requests only**: All changes targeting `main` must be developed on a dedicated feature branch (e.g., `feat/<topic>`, `fix/<topic>`, `chore/<topic>`), pushed to that branch, and merged into `main` exclusively through a Pull Request (PR).
- **Check current branch first**: Before making any commits, verify the active branch. If on `main`, create and switch to a new feature branch first.
