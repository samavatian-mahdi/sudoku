# Sudoku

A desktop Sudoku game and solver built with Python and PySide6,
featuring a modern graphical interface, four difficulty levels,
893,916 offline puzzles, and a recursive backtracking solver.

## Version

**v2.0.0 — Sudoku Game & Solver**

## Features

### Sudoku Game

- 893,916 built-in Sudoku puzzles
- Four difficulty levels
- Random puzzle selection
- Real-time game timer
- Mistake tracking
- Three mistakes allowed per game
- Three hints available per game
- Color-coded correct, incorrect, and hinted cells
- Victory and game-over detection
- Unlimited new games
- Puzzle validation before starting a game
- Automatic retry when an invalid puzzle is selected
- Graceful handling of puzzle bank loading errors
- Fully offline gameplay

### Sudoku Solver

- Automatic solving using recursive backtracking
- Input validation and duplicate detection
- Detection of unsolvable puzzles
- Automatic focus movement after entering a number
- Color-coded original and solved cells
- Confirmation before clearing the board

### General Features

- Modern graphical user interface
- Light and dark themes
- Instant theme switching
- Persistent theme preferences
- Shared theme management
- Keyboard navigation using arrow keys
- Main menu for easy navigation
- Modular, object-oriented architecture
- Cross-platform desktop interface

## Difficulty Levels

| Difficulty | Available Puzzles |
|---|---:|
| Easy | 100,000 |
| Medium | 352,643 |
| Hard | 321,592 |
| Diabolical | 119,681 |
| **Total** | **893,916** |

## Screenshots

### Main Menu

| Dark Mode | Light Mode |
|---|---|
| ![Dark Menu](screenshots/menu-dark.png) | ![Light Menu](screenshots/menu-light.png) |

### Sudoku Game

| Dark Mode | Light Mode |
|---|---|
| ![Dark Gameplay](screenshots/game-dark-playing.png) | ![Light Gameplay](screenshots/game-light-playing.png) |

### Sudoku Solver

| Before Solving | After Solving |
|---|---|
| ![Unsolved Puzzle](screenshots/solver-dark-unsolved.png) | ![Solved Puzzle](screenshots/solver-dark-solved.png) |

More screenshots are available in the
[screenshots](screenshots/) directory.

## Requirements

- Python 3.10 or later
- PySide6

## Installation

Clone the repository:

```bash
git clone https://github.com/samavatian-mahdi/sudoku.git
cd sudoku
```

### Create a Virtual Environment (Recommended)

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

### Playing Sudoku

1. Select a difficulty level from the main menu.
2. Select an empty cell and enter a number from 1 to 9.
3. Use the arrow keys to navigate between cells.
4. Use **HINT** if you need help.
5. Complete the board before making three mistakes.
6. Click **NEW GAME** to start another puzzle.
7. Click **MENU** to return to the main menu.

### Solving a Sudoku Puzzle

1. Select **SUDOKU SOLVER** from the main menu.
2. Enter the known numbers into the grid.
3. Leave unknown cells empty.
4. Click **SOLVE** to solve the puzzle.
5. Click **CLEAR** to reset the board.
6. Click **MENU** to return to the main menu.

### Cell Colors

In game mode:

| Color | Meaning |
|---|---|
| Default | Original puzzle numbers |
| Blue | Correct player input |
| Red | Incorrect player input |
| Green | Numbers revealed using hints |

In solver mode:

| Color | Meaning |
|---|---|
| Default | User-provided numbers |
| Blue | Automatically solved cells |

## Project Structure

```text
sudoku/
├── assets/
│   └── icon.png
├── puzzle-bank/
│   ├── 1.txt
│   ├── 2.txt
│   ├── 3.txt
│   ├── 4.txt
│   └── LICENSE.txt
├── screenshots/
│   ├── game-dark-playing.png
│   ├── game-dark-start.png
│   ├── game-light-playing.png
│   ├── game-light-start.png
│   ├── menu-dark.png
│   ├── menu-light.png
│   ├── solver-dark-empty.png
│   ├── solver-dark-solved.png
│   ├── solver-dark-unsolved.png
│   ├── solver-light-empty.png
│   ├── solver-light-solved.png
│   └── solver-light-unsolved.png
├── themes/
│   ├── dark.qss
│   └── light.qss
├── main.py
├── menu.py
├── game.py
├── solver.py
├── sudoku_engine.py
├── puzzle_bank.py
├── theme_manager.py
├── keyboard_filter.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Architecture

The application uses a modular, object-oriented architecture
to separate the graphical interface, game logic, puzzle
management, and theme management.

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point |
| `menu.py` | Main menu and window navigation |
| `game.py` | Gameplay, timer, hints, and mistake tracking |
| `solver.py` | Sudoku solver interface |
| `sudoku_engine.py` | Sudoku validation and solving algorithms |
| `puzzle_bank.py` | Random puzzle selection and loading |
| `theme_manager.py` | Theme management and persistent settings |
| `keyboard_filter.py` | Shared keyboard navigation |

## Technologies

- Python
- PySide6
- Qt Style Sheets (QSS)
- QSettings
- QTimer
- Qt Signals and Slots
- Qt Event Filters
- Object-Oriented Programming (OOP)
- Recursive Backtracking
- Binary File Access

## Puzzle Bank

The application includes 893,916 Sudoku puzzles stored
locally in four difficulty-based files.

The puzzle bank uses fixed-length records and direct
file seeking to select random puzzles without loading
the entire dataset into memory.

Each selected puzzle is validated and solved before
the game begins.

No internet connection is required to play or solve puzzles.

## Version History

### v2.0.0 — Sudoku Game & Solver

- Added interactive Sudoku gameplay
- Added four difficulty levels
- Added an offline bank of 893,916 puzzles
- Added random puzzle selection
- Added game timer
- Added mistake tracking
- Added hint system
- Added victory and game-over detection
- Added main menu and window navigation
- Introduced object-oriented architecture
- Separated the Sudoku solving engine
- Added centralized theme management
- Added shared keyboard navigation
- Improved puzzle validation and error handling
- Updated the graphical interface

### v1.0.0 — Initial Release

- Automatic Sudoku solving
- Recursive backtracking algorithm
- Input validation
- Light and dark themes
- Keyboard navigation
- Persistent theme preferences

## Roadmap

Possible future improvements:

- Save and resume games
- Player statistics
- Best completion times
- Sudoku recognition from images
- Standalone executable distributions
- Additional customization options

## License

The application source code is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.

## Puzzle Bank and Credits

The puzzle dataset is provided by Grant McLean
and Sudoku Exchange.

The dataset is dedicated to the public domain.
Its original license is included in
[puzzle-bank/LICENSE.txt](puzzle-bank/LICENSE.txt).

Source:

https://github.com/grantm/sudoku-exchange-puzzle-bank

Special thanks to Grant McLean for making
this dataset freely available.

## Author

Developed by **M. Mahdi Samavatian**

GitHub: https://github.com/samavatian-mahdi

If you find this project useful, consider giving it a star
on GitHub.