from typing import Optional
from PySide6.QtGui import QIcon
from PySide6.QtCore import Property
from PySide6.QtWidgets import QWidget

from core.ui.object.button.icon_button import IconButton


class MaximizeButton(IconButton):
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)

        self._expand_icon = QIcon()
        self._shrink_icon = QIcon()
    
    def set_maximize_status(self, status: bool) -> None:
        if status:
            self.setIcon(self.shrink_icon)
            self.setToolTip("Восстановить")
        else:
            self.setIcon(self.expand_icon)
            self.setToolTip("Развернуть")

    @Property(QIcon)
    def expand_icon(self) -> QIcon:
        return self._expand_icon
    
    @expand_icon.setter
    def expand_icon(self, value: QIcon) -> None:
        self._expand_icon = value
        self.set_maximize_status(False)
    
    @Property(QIcon)
    def shrink_icon(self) -> QIcon:
        return self._shrink_icon
    
    @shrink_icon.setter
    def shrink_icon(self, value: QIcon) -> None:
        self._shrink_icon = value
