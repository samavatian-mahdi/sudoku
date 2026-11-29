from pathlib import Path
from PySide6.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QMessageBox, QLabel
from PySide6.QtCore import Qt, QRegularExpression, QObject, QEvent, QSettings
from PySide6.QtGui import QRegularExpressionValidator, QFont, QIcon

def set_cell_solved(cell, solved):
    cell.setProperty("solved", solved)
    cell.style().unpolish(cell)
    cell.style().polish(cell)
    cell.update()


def apply_theme(theme):
    theme_path = Path(__file__).resolve().parent / "themes" / f"{theme}.qss"

    app.setStyleSheet(
        theme_path.read_text(encoding="utf-8")
    )

    settings.setValue("theme", theme)

    if theme == "dark":
        btn_theme.setText("☀")
    else:
        btn_theme.setText("☾")


def toggle_theme():
    current_theme = settings.value("theme", "dark")

    if current_theme == "dark":
        apply_theme("light")
    else:
        apply_theme("dark")


def move_key(cell, x, y):
    row = int(cell[-1])
    coll = int(cell[-2])
    if 0 <= row + y < 9 and 0 <= coll + x < 9:
        cell = f"cell{coll + x}{row + y}"
        next_cell = window.findChild(QLineEdit, cell)
        next_cell.setFocus()


class KeyboardFilter(QObject):

    def eventFilter(self, obj, event):

        if event.type() == QEvent.Type.KeyPress:

            if event.key() == Qt.Key.Key_Up:
                move_key(obj.objectName(), 0, -1)
                return True

            elif event.key() == Qt.Key.Key_Down:
                move_key(obj.objectName(), 0, 1)
                return True

            elif event.key() == Qt.Key.Key_Left:
                move_key(obj.objectName(), -1, 0)
                return True

            elif event.key() == Qt.Key.Key_Right:
                move_key(obj.objectName(), 1, 0)
                return True

        return False

app = QApplication([])

icon_path = Path(__file__).resolve().parent / "assets" / "icon.png"
app.setWindowIcon(QIcon(str(icon_path)))

settings = QSettings("SAMA", "Sudoku")

window = QWidget()
window.setWindowTitle("Sudoku Solver")
window.setObjectName("main_window")
window.setFixedSize(440, 610)
keyboard_filter = KeyboardFilter(window)

validator = QRegularExpressionValidator(QRegularExpression("[1-9]"))
font = QFont()
font.setPointSize(24)

lbl_title = QLabel("SUDOKU", window)
lbl_title.setGeometry(30, 15, 300, 40)
lbl_title.setObjectName("lbl_title")

lbl_subtitle = QLabel("Sudoku Solver", window)
lbl_subtitle.setGeometry(32, 55, 300, 25)
lbl_subtitle.setObjectName("lbl_subtitle")

lbl_title = QLabel("SUDOKU", window)
lbl_title.setGeometry(30, 15, 300, 40)
lbl_title.setObjectName("lbl_title")

lbl_subtitle = QLabel("Sudoku Solver", window)
lbl_subtitle.setGeometry(32, 55, 300, 25)
lbl_subtitle.setObjectName("lbl_subtitle")

for y in range(9):
    gap_y = (y // 3) * 10
    y_pos = (95 + y * 40)

    for x in range(9):
        gap_x = (x // 3) * 10
        x_pos = (30 + x * 40)

        cell = QLineEdit(window)
        cell.setGeometry(x_pos + gap_x, y_pos + gap_y, 40, 40)
        cell.setObjectName(f"cell{x}{y}")
        cell.setProperty("solved", False)
        cell.setMaxLength(1)
        cell.setFont(font)
        cell.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cell.setValidator(validator)
        cell.installEventFilter(keyboard_filter)


btn_solve = QPushButton(window)
btn_solve.setText("SOLVE")
btn_solve.setGeometry(30, 520, 180, 45)
btn_solve.setObjectName("btn_solve")
btn_solve.setFont(font)

btn_clear = QPushButton(window)
btn_clear.setText("CLEAR")
btn_clear.setGeometry(230, 520, 180, 45)
btn_clear.setObjectName("btn_clear")
btn_clear.setFont(font)

btn_theme = QPushButton(window)
btn_theme.setGeometry(365, 25, 45, 45)
btn_theme.setObjectName("btn_theme")
btn_theme.setToolTip("Change theme")
btn_theme.clicked.connect(toggle_theme)

lbl_input = QLabel("●  Your input", window)
lbl_input.setGeometry(30, 485, 180, 25)
lbl_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
lbl_input.setObjectName("lbl_input")

lbl_solved = QLabel("●  Solved cells", window)
lbl_solved.setGeometry(230, 485, 180, 25)
lbl_solved.setAlignment(Qt.AlignmentFlag.AlignCenter)
lbl_solved.setObjectName("lbl_solved")

lbl_footer = QLabel("Python & PySide6", window)
lbl_footer.setGeometry(30, 580, 250, 20)
lbl_footer.setObjectName("lbl_footer")

lbl_version = QLabel("v1.0.0", window)
lbl_version.setGeometry(310, 580, 100, 20)
lbl_version.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
lbl_version.setObjectName("lbl_version")

def validate_board(board):
    for i in range(81):
        coll = i % 9
        row = i // 9
        current_num = board[row][coll]
        if current_num != 0:
            board[row][coll] = 0
            if not is_valid(board, row, coll, current_num):
                board[row][coll] = current_num
                return False
            board[row][coll] = current_num
    return True


def is_valid(board, row, col, number):
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if number == board[i][j]:
                return False

    for i in range(9):
        if number == board[i][col]:
            return False

    if number in board[row]:
        return False
    return True


def find_empty(board):
    for r, row in enumerate(board):
        for c, coll in enumerate(row):
            if coll == 0:
                return (r, c)


def solve(board):
    empty = find_empty(board)
    if empty is None:
        return True
    
    empty_row, empty_col = empty
    for num in range(1,10):
        if is_valid(board, empty_row, empty_col, num):
            board[empty_row][empty_col] = num
            if solve(board):
                return True
            board[empty_row][empty_col] = 0
    return False


def solve_tbl():
    board = [[0 for x in range(9)] for y in range(9)] 
    count_valid_cells = 0
    for i in range(81):
        coll = i % 9
        row = i // 9

        cell = window.findChild(QLineEdit, f"cell{coll}{row}")
        value = cell.text()
        if value == "":
            value = 0
        else:
            value = int(value)
            count_valid_cells += 1
            
        board[row][coll] = value

    if count_valid_cells < 17:
        QMessageBox.information(
            window,
            "information",
            "Enter at least 17 cells!"
        )
        return
    
    if not validate_board(board):
        QMessageBox.warning(
            window,
            "warning",
            "Invalid Data!"
        )
        return
    btn_solve.setEnabled(False)
    btn_clear.setEnabled(False)
    QApplication.processEvents()

    if solve(board):
        for i in range(81):
            coll = i % 9
            row = i // 9
            my_cell = window.findChild(QLineEdit, f"cell{coll}{row}")

            if my_cell.text() == "":
                my_cell.setText(str(board[row][coll]))
                set_cell_solved(my_cell, True)

    else:
        QMessageBox.critical(
            window,
            "critical",
            "impossible Sudoku!"
        )
    btn_solve.setEnabled(True)
    btn_clear.setEnabled(True)


def clear_table():
    result = QMessageBox.question(
        window,
        "Confirm",
        "Are you sure you want to clear this board?",
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No
    )

    if result == QMessageBox.StandardButton.Yes:
        cells = window.findChildren(QLineEdit)
        for cell in cells:
            cell.clear()
            set_cell_solved(cell, False)


def auto_next_cell(text, cell):
    set_cell_solved(cell, False)

    if text != "":
        window.focusNextChild()


btn_solve.clicked.connect(solve_tbl)
btn_clear.clicked.connect(clear_table)

cells = window.findChildren(QLineEdit)
for cell in cells:
    cell.textEdited.connect(
        lambda text, c=cell: auto_next_cell(text, c)
    )



saved_theme = settings.value("theme", "dark")
apply_theme(saved_theme)

window.show()
app.exec()