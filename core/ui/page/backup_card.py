from typing import Optional
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon
from datetime import datetime

from core.style.style_manager import load_stylesheet_from_file

from core.ui.layout.backup_card import Ui_BackupCardLayout


class BackupCard(QWidget):
    def __init__(self, title: str, description: str, timestamp: float, size: float, /, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        self._title = title
        self._description = description
        self._timestamp = timestamp
        self._size = size

        self._format = "%d.%m.%Y - %H:%M"

        self._ui = Ui_BackupCardLayout()
        self._ui.setupUi(self)

        self._ui.name_label.setText(self._title)
        self._ui.description_label.setText(self._description)
        self._ui.size_label.setText(self.__size_str())
        self._ui.timestamp_label.setText(datetime.fromtimestamp(self._timestamp).strftime(self._format))

        delete_icon_size = QSize(25, 25)

        self._ui.delete_button.setIconSize(delete_icon_size)
        self._ui.delete_button.setIcon(QIcon("resources/icons/trash.svg"))

        load_stylesheet_from_file(self, "resources/styles/backup_card.qss")
    
    def __size_str(self) -> str:
        divided_size = self._size

        for modifier in ["b", "kb", "mb", "gb", "tb", "zb"]:
            if divided_size > 1024:
                divided_size /= 1024
            else:
                return f"{round(divided_size, 2)}{modifier}"
