from PySide6.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QMessageBox
from PySide6.QtCore import Qt, QRegularExpression, QObject, QEvent
from PySide6.QtGui import QRegularExpressionValidator, QFont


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

window = QWidget()
window.setWindowTitle("Sudoku Solver")
window.setFixedSize(400, 500)
keyboard_filter = KeyboardFilter(window)

validator = QRegularExpressionValidator(QRegularExpression("[1-9]"))
font = QFont()
font.setPointSize(24)


for y in range(9):
    gap_y = (y // 3) * 10
    y_pos = (10 + y * 40)

    for x in range(9):
        gap_x = (x // 3) * 10
        x_pos = (10 + x * 40)

        cell = QLineEdit(window)
        cell.setGeometry(x_pos + gap_x, y_pos + gap_y, 40, 40)
        cell.setObjectName(f"cell{x}{y}")
        cell.setMaxLength(1)
        cell.setFont(font)
        cell.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cell.setValidator(validator)
        cell.installEventFilter(keyboard_filter)


#### TEST DATA:
# puzzle = "5...27..9..41......1..5.3...92.6.8...5......66..7..29.8...7...2.......8...9..36.."
# puzzle = puzzle.replace(".", "0")

puzzle = "040050030090010060007304800060000020000603000400000006050908070706000409000020000"

for i, p in enumerate(puzzle):
    coll = i % 9
    row = i // 9
    if p != "0":
        my_cell = window.findChild(QLineEdit, f"cell{coll}{row}")
        my_cell.setText(p)
# TEST DATA


btn_solve = QPushButton(window)
btn_solve.setText("SOLVE")
btn_solve.setGeometry(20, 420, 130, 50)
btn_solve.setObjectName("btn_solve")
btn_solve.setFont(font)

btn_clear = QPushButton(window)
btn_clear.setText("CLEAR")
btn_clear.setGeometry(250, 420, 130, 50)
btn_clear.setObjectName("btn_clear")
btn_clear.setFont(font)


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
                my_cell.setStyleSheet("color: blue;")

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
            cell.setStyleSheet("color: black;")


def auto_next_cell(text, cell):
    cell.setStyleSheet("color: black;")

    if text != "":
        window.focusNextChild()


btn_solve.clicked.connect(solve_tbl)
btn_clear.clicked.connect(clear_table)

cells = window.findChildren(QLineEdit)
for cell in cells:
    cell.textEdited.connect(
        lambda text, c=cell: auto_next_cell(text, c)
    )


window.show()
app.exec()