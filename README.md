# Sudoku Solver

A lightweight desktop Sudoku solver built with Python and PySide6, featuring a modern graphical interface, light and dark themes, and a recursive backtracking algorithm.

## Features

- Automatic Sudoku solving using recursive backtracking
- Input validation and duplicate detection
- Detection of unsolvable puzzles
- Keyboard navigation using arrow keys
- Automatic focus movement after entering a number
- Color-coded original and solved cells
- Light and dark themes
- Instant theme switching
- Persistent theme preferences
- Confirmation before clearing the board
- Cross-platform desktop interface

## Screenshots

### Dark Mode

| Before solving | After solving |
|---|---|
| ![Dark Unsolved](screenshots/dark-unsolved.png) | ![Dark Solved](screenshots/dark-solved.png) |

### Light Mode

| Before solving | After solving |
|---|---|
| ![Light Unsolved](screenshots/light-unsolved.png) | ![Light Solved](screenshots/light-solved.png) |

## Requirements

- Python 3.10 or later
- PySide6

## Installation

Clone the repository:

```bash
git clone https://github.com/samavatian-mahdi/sudoku.git
cd sudoku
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

1. Enter the known numbers into the Sudoku grid.
2. Leave unknown cells empty.
3. Click **SOLVE** to solve the puzzle.
4. Click **CLEAR** to clear the board.
5. Use the theme button to switch between light and dark modes.

## Project Structure

```text
sudoku/
├── assets/
│   └── icon.png
├── themes/
│   ├── dark.qss
│   └── light.qss
├── screenshots/
│   ├── dark-solved.png
│   ├── dark-unsolved.png
│   ├── light-solved.png
│   └── light-unsolved.png
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Technologies

- Python
- PySide6
- Qt Style Sheets (QSS)
- QSettings
- Recursive Backtracking

## Roadmap

Future versions may include:

- Interactive Sudoku gameplay
- Multiple difficulty levels
- Random puzzle selection
- Game timer
- Player progress tracking

## Version

**v1.0.0 — Initial Release**

## License

This project is licensed under the MIT License.

## Puzzle Bank and Credits

The game includes 893,916 Sudoku puzzles across four
difficulty levels: Easy, Medium, Hard, and Diabolical.

The puzzle dataset is provided by Grant McLean
and Sudoku Exchange.

The dataset is dedicated to the public domain.
Its original license is included in
`puzzle-bank/LICENSE.txt`.

Source:
https://github.com/grantm/sudoku-exchange-puzzle-bank

Special thanks to Grant McLean for making
this dataset freely available.

## Author

Developed by **M. Mahdi Samavatian**

If you find this project useful, consider giving it a star on GitHub.