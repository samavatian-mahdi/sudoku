from pathlib import Path
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from menu import MenuWindow
from theme_manager import ThemeManager


app = QApplication([])

icon_path = Path(__file__).resolve().parent / "assets" / "icon.png"
app.setWindowIcon(QIcon(str(icon_path)))

theme_manager = ThemeManager(app)
theme_manager.apply_theme()

window = MenuWindow(theme_manager)
window.show()

app.exec()