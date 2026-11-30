from PySide6.QtCore import QSettings
from pathlib import Path


class ThemeManager:
    def __init__(self, app):
        self.app = app
        self.settings = QSettings("SAMA", "Sudoku")
        self.current_theme = self.settings.value("theme", "dark")

    def apply_theme(self):
        theme_path = Path(__file__).resolve().parent / "themes" / f"{self.current_theme}.qss"

        self.app.setStyleSheet(
            theme_path.read_text(encoding="utf-8")
        )

    def toggle_theme(self):
        if self.current_theme == "dark":
            self.current_theme = "light"
        else:
            self.current_theme = "dark"

        self.apply_theme()
        self.settings.setValue("theme", self.current_theme)