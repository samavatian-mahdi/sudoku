from PySide6.QtCore import Qt, QObject, QEvent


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