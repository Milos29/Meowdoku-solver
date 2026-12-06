# Meowdoku Solver

A fully automated Python bot that plays **Meowdoku: Brain Puzzle Games** (by Oakever Games) hands-free—reading puzzles directly from your screen, solving them, clicking the answers, and advancing through levels on its own.

## About

Meowdoku is a logic puzzle in which cats must be placed on a grid while satisfying several constraints:

- Each row must contain exactly one cat.
- Each column must contain exactly one cat.
- Each colored region must contain exactly one cat.
- Cats cannot touch each other, including diagonally.

Once started, this program runs in a continuous loop and handles everything automatically—you don't need to input the board or click anything yourself:

1. Captures a screenshot and detects the grid, region colors, and any pre-placed cats.
2. Solves the puzzle using constraint propagation and backtracking.
3. Clicks the solution tiles on screen to complete the level.
4. Dismisses the leaderboard popup, clicks **Next Level**, attempts to skip any ads, and immediately moves on to the next puzzle.

## Algorithm

The solver combines two approaches:

- **Constraint Propagation:** Eliminates cells that cannot contain a cat based on the current placements and puzzle constraints.
- **Backtracking:** Explores the remaining possibilities when logical deductions are insufficient, undoing placements that lead to contradictions.

## Requirements

- Python 3.10 or later
- [keyboard](https://pypi.org/project/keyboard/)
- [PyAutoGUI](https://pypi.org/project/PyAutoGUI/)
- [Pillow](https://pypi.org/project/Pillow/)

Install the required dependencies using:

```bash
pip install -r requirements.txt
```

## Configuration

Screen detection and clicking rely on **hardcoded pixel coordinates and sizes** in `image.py`, calibrated for a specific monitor resolution, DPI scaling, and Google Play Games window position. Before running the bot on a different PC, update these constants at the top of `image.py` to match your setup:

- `WINDOW_LEFT`, `WINDOW_RIGHT` — Horizontal pixel bounds of the game window.
- `CAT_COUNTER_Y`, `CAT_WIDTH`, `CATS_WHITE_SPACE` — Y-coordinate, width, and spacing of the cat counter icons above the board.
- `FIRST_TILE_Y` — Starting Y-coordinate used to detect the top-left corner of the puzzle grid.
- `NEXT_LEVEL_COORD`, `NEXT_LEVEL_COLOR` — Position and RGB color of the "Next Level" button.
- `SKIP_LDB_COORD` — Coordinate clicked to dismiss the leaderboard popup.
- `IS_AD_COORD`, `IS_AD_COLOR`, `AD_COORDS` — Pixel check and click coordinates used to detect and close ads.
- `SKIP_GLD_FISH_COORD`, `SKIP_GLD_FISH_COLOR` — Pixel check and click coordinates used to detect and skip golden fish levels.

> **Tip:** You can set `MODE = 2` in `main.py` to save a screenshot (`screenshot.png`) and inspect coordinates/RGB colors for your screen. Playing offline is also recommended so ads don't interrupt or waste time.

## Usage

1. Open **Meowdoku** (e.g., via Google Play Games on PC) and start any level so the puzzle grid is visible on screen.
2. Run the bot:

```bash
python main.py
```

3. Don't move the mouse—just wait and let it run. It will automatically solve the current level, move to the next one, and keep going indefinitely.
4. Press **`ESC`** at any time to stop the bot.

## Disclaimer

This is an independent, fan-made project and is not affiliated with, endorsed by, or sponsored by Oakever Games.
