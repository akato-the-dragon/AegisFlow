from typing import Optional
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon

from core.style.style_manager import load_stylesheet_from_file
from core.ui.layout.settings_page import Ui_SettingsPageLayout

class SettingsPage(QWidget):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        self._ui = Ui_SettingsPageLayout()
        self._ui.setupUi(self)

        load_stylesheet_from_file(self, "resources/styles/settings_page.qss")
