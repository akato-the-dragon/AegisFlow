from PySide6.QtWidgets import QWidget

from core.ui.layout.source_popup import Ui_SourcePopupLayout
from core.ui.object.widget.popup_core import CorePopup

from core.style.style_manager import load_stylesheet_from_file


class SourcePopup(CorePopup):
    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)

        self._ui = Ui_SourcePopupLayout()
        self._ui.setupUi(self)

        # Connect buttons
        self._ui.back_button.clicked.connect(self.close)

        load_stylesheet_from_file(self, "resources/styles/source_popup.qss")

