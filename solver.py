from PySide6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QMessageBox, QApplication
from PySide6.QtCore import Qt, QRegularExpression, QObject, QEvent, Signal
from PySide6.QtGui import QRegularExpressionValidator, QFont
from sudoku_engine import validate_board, solve


class KeyboardFilter(QObject):
    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.KeyPress:

            if event.key() == Qt.Key.Key_Up:
                self.parent().move_key(obj.objectName(), 0, -1)
                return True

            elif event.key() == Qt.Key.Key_Down:
                self.parent().move_key(obj.objectName(), 0, 1)
                return True

            elif event.key() == Qt.Key.Key_Left:
                self.parent().move_key(obj.objectName(), -1, 0)
                return True

            elif event.key() == Qt.Key.Key_Right:
                self.parent().move_key(obj.objectName(), 1, 0)
                return True
        return False


class SolverWindow(QWidget):

    window_closed = Signal()

    def __init__(self, theme_manager):
        super().__init__()
        self.theme_manager = theme_manager
        self.setWindowTitle("Sudoku Solver")
        self.setFixedSize(440, 610)
        self.setObjectName("main_window")

        self.keyboard_filter = KeyboardFilter(self)

        self.lbl_title = QLabel("SUDOKU", self)
        self.lbl_title.setGeometry(30, 15, 300, 40)
        self.lbl_title.setObjectName("lbl_title")

        self.lbl_subtitle = QLabel("Sudoku Solver", self)
        self.lbl_subtitle.setGeometry(32, 55, 300, 25)
        self.lbl_subtitle.setObjectName("lbl_subtitle")

        self.validator = QRegularExpressionValidator(QRegularExpression("[1-9]"))

        self.cell_font = QFont()
        self.cell_font.setPointSize(24)

        for y in range(9):
            gap_y = (y // 3) * 10
            y_pos = (95 + y * 40)

            for x in range(9):
                gap_x = (x // 3) * 10
                x_pos = (30 + x * 40)

                cell = QLineEdit(self)
                cell.setGeometry(x_pos + gap_x, y_pos + gap_y, 40, 40)
                cell.setObjectName(f"cell{x}{y}")
                cell.setProperty("solved", False)
                cell.setMaxLength(1)
                cell.setFont(self.cell_font)
                cell.setAlignment(Qt.AlignmentFlag.AlignCenter)
                cell.setValidator(self.validator)
                cell.installEventFilter(self.keyboard_filter)
                cell.textEdited.connect(
                    lambda text, c=cell: self.auto_next_cell(text, c)
                )

        self.btn_solve = QPushButton(self)
        self.btn_solve.setText("SOLVE")
        self.btn_solve.setGeometry(30, 520, 180, 45)
        self.btn_solve.setObjectName("btn_solve")
        self.btn_solve.setFont(self.cell_font)
        self.btn_solve.clicked.connect(self.solve_tbl)

        self.btn_clear = QPushButton(self)
        self.btn_clear.setText("CLEAR")
        self.btn_clear.setGeometry(230, 520, 180, 45)
        self.btn_clear.setObjectName("btn_clear")
        self.btn_clear.setFont(self.cell_font)
        self.btn_clear.clicked.connect(self.clear_table)

        self.btn_theme = QPushButton(self)
        self.btn_theme.setGeometry(365, 25, 45, 45)
        self.btn_theme.setObjectName("btn_theme")
        self.btn_theme.setToolTip("Change theme")
        self.btn_theme.clicked.connect(self.theme_manager.toggle_theme)
        self.btn_theme.clicked.connect(self.update_theme_button)
        self.update_theme_button()

        self.lbl_input = QLabel("●  Your input", self)
        self.lbl_input.setGeometry(30, 485, 180, 25)
        self.lbl_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_input.setObjectName("lbl_input")

        self.lbl_solved = QLabel("●  Solved cells", self)
        self.lbl_solved.setGeometry(230, 485, 180, 25)
        self.lbl_solved.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_solved.setObjectName("lbl_solved")

        self.lbl_footer = QLabel("Python & PySide6", self)
        self.lbl_footer.setGeometry(30, 580, 250, 20)
        self.lbl_footer.setObjectName("lbl_footer")

        self.lbl_version = QLabel("v1.0.0", self)
        self.lbl_version.setGeometry(310, 580, 100, 20)
        self.lbl_version.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.lbl_version.setObjectName("lbl_version")

    def clear_table(self):
        result = QMessageBox.question(
            self,
            "Confirm",
            "Are you sure you want to clear this board?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if result == QMessageBox.StandardButton.Yes:
            cells = self.findChildren(QLineEdit)
            for cell in cells:
                cell.clear()
                self.set_cell_solved(cell, False)

    def set_cell_solved(self, cell, solved):
        cell.setProperty("solved", solved)
        cell.style().unpolish(cell)
        cell.style().polish(cell)
        cell.update()

    def auto_next_cell(self, text, cell):
        self.set_cell_solved(cell, False)
        if text != "":
            self.focusNextChild()

    def move_key(self, cell_name, x, y):
        row = int(cell_name[-1])
        col = int(cell_name[-2])
        if 0 <= row + y < 9 and 0 <= col + x < 9:
            cell_name = f"cell{col + x}{row + y}"
            next_cell = self.findChild(QLineEdit, cell_name)
            next_cell.setFocus()

    def solve_tbl(self):
        board = [[0] * 9 for _ in range(9)]
        filled_count = 0

        for i in range(81):
            coll = i % 9
            row = i // 9

            cell = self.findChild(QLineEdit, f"cell{coll}{row}")
            value = cell.text()
            if value == "":
                value = 0
            else:
                value = int(value)
                filled_count += 1

            board[row][coll] = value

        if filled_count < 17:
            QMessageBox.information(
                self,
                "information",
                "Enter at least 17 cells!"
            )
            return
        
        if not validate_board(board):
            QMessageBox.warning(
                self,
                "warning",
                "The board contains conflicting numbers!"
            )
            return
        
        self.btn_solve.setEnabled(False)
        self.btn_clear.setEnabled(False)
        QApplication.processEvents()

        if solve(board):
            for i in range(81):
                coll = i % 9
                row = i // 9
                my_cell = self.findChild(QLineEdit, f"cell{coll}{row}")

                if my_cell.text() == "":
                    my_cell.setText(str(board[row][coll]))
                    self.set_cell_solved(my_cell, True)

        else:
            QMessageBox.critical(
                self,
                "critical",
                "This Sudoku has no solution!"
            )
        self.btn_solve.setEnabled(True)
        self.btn_clear.setEnabled(True)

    def update_theme_button(self):
        if self.theme_manager.current_theme == "dark":
            self.btn_theme.setText("☀")
        else:
            self.btn_theme.setText("☾")

    def closeEvent(self, event):
        self.window_closed.emit()
        event.accept()