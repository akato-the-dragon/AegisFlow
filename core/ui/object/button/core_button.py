from typing import Optional
from PySide6.QtCore import QEvent, QTimer
from PySide6.QtWidgets import QPushButton, QWidget

from core.ui.object.label.tooltip import ToolTip


class CoreButton(QPushButton):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        self._tooltip = ToolTip("", self)

        self.show_duration = 1000

        self.__show_timer = QTimer()
        self.__show_timer.setSingleShot(True)
        self.__show_timer.timeout.connect(self._tooltip.show)

        self.hide_duration = 250

        self.__hide_timer = QTimer()
        self.__hide_timer.setSingleShot(True)
        self.__hide_timer.timeout.connect(self._tooltip.hide)

    def toolTip(self) -> str:
        return self._tooltip.text()

    def setToolTip(self, tooltip: str) -> None:
        self._tooltip.setText(tooltip)

    def enterEvent(self, event: QEvent) -> None:
        if self._tooltip.text():
            self.__show_timer.start(self.show_duration)
        super().enterEvent(event)
    
    def leaveEvent(self, event: QEvent) -> None:
        self.__show_timer.stop()
        self.__hide_timer.start(self.hide_duration)
        super().leaveEvent(event)

    @property
    def tooltip(self) -> ToolTip:
        return self._tooltip
