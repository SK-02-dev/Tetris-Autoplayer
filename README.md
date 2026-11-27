# Tetris-Autoplayer
A Python Tetris Autoplayer that uses two-piece lookahead and a custom heuristic evaluation function to select moves.

## How it works

Instead of choosing moves randomly, the autoplayer:

1. Simulates possible rotations, horizontal movements, and drops for the current piece.
2. Looks one piece further ahead by simulating possible placements of the next piece.
3. Evaluates the resulting boards and selects the sequence of moves with the highest score.

Its evaluation function considers:

- Score gained: Rewards clearing lines, particularly multiple lines at once.
- Holes: Penalises empty cells trapped beneath blocks.
- Surface bumpiness: Favours manageable column-height differences.
- Maximum height: Applies a growing penalty as the stack approaches the top.
- Right-side well: Encourages keeping the rightmost column available for a vertical I-piece and potential four-line clears.
- Unwanted left-side wells: Discourages accidental deep gaps/the creation of another well in the left most column.

The search also avoids unnecessary sideways moves once a piece reaches the edge of the board. This reduces computation time, which was quite high in previous versions of the Autoplayer. 

## Running the project

Requires **Python 3**. The core autoplayer uses only Python's standard library.

From the project folder, start the visual interface:

```bash
python visual.py
```

To play manually:

```bash
python visual.py -m
```

Alternative interfaces provided by the game framework include:

```bash
python cmdline.py
```

Or, with Pygame installed (`pip install pygame`):

```bash
python visual-pygame.py
```

Depending on your system, replace `python` with `python3`.

## Project files

- `player.py` — Autoplayer implementation and heuristic search.
- `board.py` — Board state, pieces, movement, and game rules.
- `visual.py` — Main visual interface.
- `cmdline.py` / `visual-pygame.py` — Alternative interfaces, if included.
