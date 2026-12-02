from PySide6.QtWidgets import QWidget, QLabel, QPushButton, QMessageBox
from PySide6.QtCore import Qt
from solver import SolverWindow
from game import GameWindow


class MenuWindow(QWidget):
    def __init__(self, theme_manager):
        super().__init__()
        self.theme_manager = theme_manager
        self.setWindowTitle("Sudoku")
        self.setFixedSize(320, 520)
        self.setObjectName("main_window")

        self.lbl_title = QLabel("SUDOKU", self)
        self.lbl_title.setGeometry(10, 15, 300, 40)
        self.lbl_title.setObjectName("lbl_title")
        self.lbl_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.lbl_subtitle = QLabel("Select game mode", self)
        self.lbl_subtitle.setGeometry(10, 60, 300, 40)
        self.lbl_subtitle.setObjectName("lbl_subtitle")
        self.lbl_subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.btn_solver = QPushButton(self)
        self.btn_solver.setText("SUDOKU SOLVER")
        self.btn_solver.setGeometry(25, 120, 270, 45)
        self.btn_solver.setObjectName("btn_solver")
        self.btn_solver.clicked.connect(self.open_solver)

        self.btn_easy = QPushButton(self)
        self.btn_easy.setText("EASY")
        self.btn_easy.setGeometry(25, 195, 270, 48)
        self.btn_easy.setObjectName("btn_easy")
        self.btn_easy.clicked.connect(
            lambda: self.open_game(1)
        )

        self.btn_medium = QPushButton(self)
        self.btn_medium.setText("MEDIUM")
        self.btn_medium.setGeometry(25, 255, 270, 48)
        self.btn_medium.setObjectName("btn_medium")
        self.btn_medium.clicked.connect(
            lambda: self.open_game(2)
        )

        self.btn_hard = QPushButton(self)
        self.btn_hard.setText("HARD")
        self.btn_hard.setGeometry(25, 315, 270, 48)
        self.btn_hard.setObjectName("btn_hard")
        self.btn_hard.clicked.connect(
            lambda: self.open_game(3)
        )

        self.btn_diabolical = QPushButton(self)
        self.btn_diabolical.setText("DIABOLICAL")
        self.btn_diabolical.setGeometry(25, 375, 270, 48)
        self.btn_diabolical.setObjectName("btn_diabolical")
        self.btn_diabolical.clicked.connect(
            lambda: self.open_game(4)
        )

        self.btn_exit = QPushButton(self)
        self.btn_exit.setText("EXIT")
        self.btn_exit.setGeometry(25, 440, 270, 35)
        self.btn_exit.setObjectName("btn_exit")
        self.btn_exit.clicked.connect(self.close)

        self.lbl_footer = QLabel("Python & PySide6", self)
        self.lbl_footer.setGeometry(10, 490, 150, 25)
        self.lbl_footer.setObjectName("lbl_footer")
        self.lbl_footer.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        self.lbl_version = QLabel("v2.0.0", self)
        self.lbl_version.setGeometry(160, 490, 150, 25)
        self.lbl_version.setObjectName("lbl_version")
        self.lbl_version.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.btn_theme = QPushButton(self)
        self.btn_theme.setGeometry(280, 5, 35, 35)
        self.btn_theme.setObjectName("btn_theme")
        self.btn_theme.setToolTip("Change theme")
        self.btn_theme.clicked.connect(self.theme_manager.toggle_theme)
        self.btn_theme.clicked.connect(self.update_theme_button)
        self.update_theme_button()

    
    def update_theme_button(self):
        if self.theme_manager.current_theme == "dark":
            self.btn_theme.setText("☀")
        else:
            self.btn_theme.setText("☾")

    def open_solver(self):
        self.solver_window = SolverWindow(self.theme_manager)
        self.solver_window.window_closed.connect(self.return_to_menu)
        self.solver_window.show()
        self.hide()

    def open_game(self, difficulty):
        try:
            self.game_window = GameWindow(self.theme_manager, difficulty)
        except RuntimeError as e:
            QMessageBox.critical(
                self,
                "Error!",
                str(e)
            )
            return
            
        self.game_window.window_closed.connect(self.return_to_menu)
        self.game_window.show()
        self.hide()

    def return_to_menu(self):
        self.update_theme_button()
        self.show()