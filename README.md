# Meowdoku Solver

A Python-based solver for **Meowdoku: Brain Puzzle Games**, developed by Oakever Games.

## About

Meowdoku is a logic puzzle in which cats must be placed on a grid while satisfying several constraints:

- Each row must contain exactly one cat.
- Each column must contain exactly one cat.
- Each colored region must contain exactly one cat.
- Cats cannot touch each other, including diagonally.

This project automates the solving process using constraint propagation and backtracking.

## Algorithm

The solver combines two approaches:

- **Constraint Propagation:** Eliminates cells that cannot contain a cat based on the current placements and puzzle constraints.
- **Backtracking:** Explores the remaining possibilities when logical deductions are insufficient, undoing placements that lead to contradictions.

## Requirements

- Python 3.9 or later
- [keyboard](https://pypi.org/project/keyboard/)
- [PyAutoGUI](https://pypi.org/project/PyAutoGUI/)
- [Pillow](https://pypi.org/project/Pillow/)

Install the required dependencies using:

```bash
pip install -r requirements.txt
```

## Configuration

Screen detection and clicking rely on **hardcoded pixel coordinates and sizes** in `image.py`, calibrated for a specific monitor resolution, DPI scaling, and Google Play Games window position. Before running the solver on a different PC, you will need to update these values to match your setup:

- `WINDOW_LEFT`, `WINDOW_RIGHT` — Horizontal pixel bounds of the game window.
- `CAT_COUNTER_Y`, `CAT_WIDTH`, `CATS_WHITE_SPACE` — Y-coordinate, width, and spacing of the cat counter icons above the board.
- `FIRST_TILE_Y` — Starting Y-coordinate used to detect the top-left corner of the puzzle grid.
- `NEXT_LEVEL_COORD`, `NEXT_LEVEL_COLOR` — Position and RGB color of the "Next Level" button.
- Click/pixel coordinates inside `go_next_level()` and `skip_ads()` (for closing leaderboards and ads).

> **Tip:** You can use `MODE = 2` in `main.py` (or `pyautogui.displayMousePosition()`) to capture a screenshot and inspect pixel coordinates and RGB values on your screen. Playing offline is also recommended to avoid ads interfering with `skip_ads()`.

## Usage

Run the solver using:

```bash
python main.py
```

## Disclaimer

This is an independent, fan-made project and is not affiliated with, endorsed by, or sponsored by Oakever Games.
