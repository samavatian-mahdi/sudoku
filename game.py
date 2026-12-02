from PySide6.QtWidgets import QWidget, QLabel, QPushButton, QLineEdit, QMessageBox
from PySide6.QtCore import Signal, Qt, QRegularExpression, QTimer
from PySide6.QtGui import QRegularExpressionValidator, QFont
from puzzle_bank import PuzzleBank
from sudoku_engine import solve, validate_board
from keyboard_filter import KeyboardFilter


class GameWindow(QWidget):
    window_closed = Signal()

    def __init__(self, theme_manager, difficulty):
        super().__init__()
        self.theme_manager = theme_manager
        self.difficulty = difficulty
        self.keyboard_filter = KeyboardFilter(self)

        self.elapsed_seconds = 0
        self.hints_remaining = 3
        self.mistakes = 0

        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.update_timer)

        self.puzzle_bank = PuzzleBank()

        if not self.load_puzzle():
            raise RuntimeError("Unable to load a valid Sudoku puzzle.")

        self.setWindowTitle("Sudoku Game")
        self.setFixedSize(440, 670)
        self.setObjectName("main_window")

        self.lbl_title = QLabel("SUDOKU", self)
        self.lbl_title.setGeometry(30, 15, 300, 40)
        self.lbl_title.setObjectName("lbl_title")

        self.difficulty_names = {
            1: "EASY",
            2:	"MEDIUM",
            3:	"HARD",
            4:	"DIABOLICAL"
        }

        self.lbl_subtitle = QLabel(self.difficulty_names[difficulty], self)
        self.lbl_subtitle.setGeometry(32, 55, 300, 25)
        self.lbl_subtitle.setObjectName("lbl_subtitle")

        self.btn_theme = QPushButton(self)
        self.btn_theme.setGeometry(365, 25, 45, 45)
        self.btn_theme.setObjectName("btn_theme")
        self.btn_theme.setToolTip("Change theme")
        self.btn_theme.clicked.connect(self.theme_manager.toggle_theme)
        self.btn_theme.clicked.connect(self.update_theme_button)
        self.update_theme_button()

        self.lbl_time_title = QLabel("TIME", self)
        self.lbl_time_title.setGeometry(30, 90, 120, 20)
        self.lbl_time_title.setObjectName("lbl_time_title")
        self.lbl_time_title.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        self.lbl_time_value = QLabel("00:00", self)
        self.lbl_time_value.setGeometry(30, 110, 120, 30)
        self.lbl_time_value.setObjectName("lbl_time_value")
        self.lbl_time_value.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        self.lbl_mistakes_title = QLabel("MISTAKES", self)
        self.lbl_mistakes_title.setGeometry(160, 90, 120, 20)
        self.lbl_mistakes_title.setObjectName("lbl_mistakes_title")
        self.lbl_mistakes_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.lbl_mistakes_value = QLabel("0 / 3", self)
        self.lbl_mistakes_value.setGeometry(160, 110, 120, 30)
        self.lbl_mistakes_value.setObjectName("lbl_mistakes_value")
        self.lbl_mistakes_value.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.lbl_hints_title = QLabel("HINTS", self)
        self.lbl_hints_title.setGeometry(290, 90, 120, 20)
        self.lbl_hints_title.setObjectName("lbl_hints_title")
        self.lbl_hints_title.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.lbl_hints_value = QLabel("3", self)
        self.lbl_hints_value.setGeometry(290, 110, 120, 30)
        self.lbl_hints_value.setObjectName("lbl_hints_value")
        self.lbl_hints_value.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.validator = QRegularExpressionValidator(QRegularExpression("[1-9]"))

        self.cell_font = QFont()
        self.cell_font.setPointSize(24)

        for y in range(9):
            gap_y = (y // 3) * 10
            y_pos = (150 + y * 40)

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
                cell.textEdited.connect(lambda text, c=cell: self.check_input(c, text))

        self.btn_hint = QPushButton(self)
        self.btn_hint.setGeometry(30, 550, 380, 40)
        self.btn_hint.setObjectName("btn_hint")
        self.btn_hint.setText("HINT")
        self.btn_hint.setToolTip("HINT")
        self.btn_hint.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_hint.clicked.connect(self.give_hint)

        self.btn_new_game = QPushButton(self)
        self.btn_new_game.setGeometry(30, 605, 180, 35)
        self.btn_new_game.setObjectName("btn_new_game")
        self.btn_new_game.setText("NEW GAME")
        self.btn_new_game.setToolTip("NEW GAME")
        self.btn_new_game.clicked.connect(self.new_game)

        self.btn_menu = QPushButton(self)
        self.btn_menu.setGeometry(230, 605, 180, 35)
        self.btn_menu.setObjectName("btn_menu")
        self.btn_menu.setText("MENU")
        self.btn_menu.setToolTip("MENU")
        self.btn_menu.clicked.connect(self.close)

        self.lbl_footer = QLabel("Python & PySide6", self)
        self.lbl_footer.setGeometry(30, 645, 250, 20)
        self.lbl_footer.setObjectName("lbl_footer")

        self.lbl_version = QLabel("v2.0.0", self)
        self.lbl_version.setGeometry(310, 645, 100, 20)
        self.lbl_version.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.lbl_version.setObjectName("lbl_version")
        
        self.display_puzzle()
        self.timer.start()

    def move_key(self, cell_name, x, y):
        row = int(cell_name[-1])
        col = int(cell_name[-2])
        if 0 <= row + y < 9 and 0 <= col + x < 9:
            cell_name = f"cell{col + x}{row + y}"
            next_cell = self.findChild(QLineEdit, cell_name)
            next_cell.setFocus()
            
    def check_victory(self):
        for i in range(81):
            col = i % 9
            row = i // 9
            value = str(self.solution[row][col])
            cell = self.findChild(QLineEdit, f"cell{col}{row}")
            if value != cell.text():
                return False
        return True

    def give_hint(self):
        cell = self.focusWidget()
        if not isinstance(cell, QLineEdit):
            return
        cell_name = cell.objectName()
        row = int(cell_name[-1])
        col = int(cell_name[-2])

        correct_value = str(self.solution[row][col])
        if cell.text() == correct_value:
            return
        
        cell.setText(correct_value)
        cell.setProperty("mistake", False)
        cell.setProperty("hinted", True)
        cell.setReadOnly(True)
        self.refresh_cell_style(cell)
        self.hints_remaining -= 1
        self.lbl_hints_value.setText(str(self.hints_remaining))

        if self.hints_remaining == 0:
            self.btn_hint.setEnabled(False)

        if self.check_victory():
            self.victory()

    def victory(self):
        self.timer.stop()
        cells = self.findChildren(QLineEdit)
        self.btn_hint.setEnabled(False)
        for cell in cells:
            cell.setReadOnly(True)

        QMessageBox.information(
            self,
            "Congratulations!",
            "You have successfully solved the Sudoku!"
        )

    def game_over(self):
        self.timer.stop()
        cells = self.findChildren(QLineEdit)
        self.btn_hint.setEnabled(False)
        for cell in cells:
            cell.setReadOnly(True)

        QMessageBox.warning(
            self,
            "warning",
            "You have made 3 mistakes.\nBetter luck next time!"
        )

    def check_input(self, cell, text):
        if text == "":
            cell.setProperty("mistake", False)
            self.refresh_cell_style(cell)
            return
        
        cell_name = cell.objectName()
        row = int(cell_name[-1])
        col = int(cell_name[-2])

        if int(text) == self.solution[row][col]:
            cell.setProperty("mistake", False)
        else:
            cell.setProperty("mistake", True)
            self.mistakes += 1
            self.lbl_mistakes_value.setText(f"{self.mistakes} / 3")

        self.refresh_cell_style(cell)
        if self.mistakes == 3:
            self.game_over()
        elif self.check_victory():
            self.victory()

    def prepare_solution(self, puzzle):
        if len(puzzle) != 81 or not all(c in "1234567890" for c in puzzle):
            return None
        
        board = [[0] * 9 for _ in range(9)]

        for i in range(81):
            col = i % 9
            row = i // 9
            board[row][col] = int(puzzle[i])
        
        if not validate_board(board):
            return None

        if solve(board):
            return board
        else:
            return None

    def load_puzzle(self):
        for _ in range(10):
            try:
                puzzle = self.puzzle_bank.get_puzzle(self.difficulty)
            except (OSError, ValueError):
                return False

            solution = self.prepare_solution(puzzle)
            if solution is not None:
                self.puzzle = puzzle
                self.solution = solution
                return True
        return False

    def update_timer(self):
        self.elapsed_seconds += 1
        minutes = self.elapsed_seconds // 60
        seconds = self.elapsed_seconds % 60
        self.lbl_time_value.setText(f"{minutes:02d}:{seconds:02d}")

    def new_game(self):
        if not self.load_puzzle():
            QMessageBox.critical(
                self,
                "Error!",
                "Unable to load a valid Sudoku puzzle"
            )
            return
                    
        self.timer.stop()
        self.elapsed_seconds = 0
        self.hints_remaining = 3
        self.lbl_hints_value.setText(str(self.hints_remaining))
        self.lbl_time_value.setText("00:00")
        self.mistakes = 0
        self.lbl_mistakes_value.setText("0 / 3")
        self.display_puzzle()
        self.btn_hint.setEnabled(True)
        self.timer.start()

    def display_puzzle(self):
        for i in range(81):
            col = i % 9
            row = i // 9
            value = self.puzzle[i]
            cell = self.findChild(QLineEdit, f"cell{col}{row}")
            cell.setProperty("mistake", False)
            cell.setProperty("hinted", False)

            if value == "0":
                cell.clear()
                cell.setReadOnly(False)
                cell.setProperty("given", False)
            else:
                cell.setText(value)
                cell.setReadOnly(True)
                cell.setProperty("given", True)
            self.refresh_cell_style(cell)

    def refresh_cell_style(self, cell):
        cell.style().unpolish(cell)
        cell.style().polish(cell)
        cell.update()


    def closeEvent(self, event):
        self.window_closed.emit()
        self.timer.stop()
        event.accept()

    def update_theme_button(self):
        if self.theme_manager.current_theme == "dark":
            self.btn_theme.setText("☀")
        else:
            self.btn_theme.setText("☾")