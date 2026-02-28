from PySide6.QtCore import QSize
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QIcon, QPixmap
from qframelesswindow import TitleBarBase
from qframelesswindow.utils import toggleMaxState

from core.style.style_manager import load_stylesheet_from_file

from core.ui.layout.title_bar import Ui_TitleBarLayout


class TitleBar(TitleBarBase):
    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)

        self._ui = Ui_TitleBarLayout()
        self._ui.setupUi(self)

        self.closeBtn.hide()
        self.maxBtn.hide()
        self.minBtn.hide()

        self._ui.close_button.clicked.connect(self.window().close)
        self._ui.maximize_button.clicked.connect(lambda: toggleMaxState(self.window()))
        self._ui.minimize_button.clicked.connect(self.window().showMinimized)

        self._ui.name_label.setText("AegisFlow")
        self._ui.version_label.setText("1.0.0.0")

        load_stylesheet_from_file(self, "resources/styles/title_bar.qss")

        control_icon_size = QSize(25, 25)

        self._ui.minimize_button.setIconSize(control_icon_size)
        self._ui.minimize_button.setIcon(QIcon("resources/icons/minimize.svg"))

        self._ui.maximize_button.setIconSize(control_icon_size)
        self._ui.maximize_button.expand_icon = QIcon("resources/icons/maximize_expand.svg")
        self._ui.maximize_button.shrink_icon = QIcon("resources/icons/maximize_shrink.svg")

        self._ui.close_button.setIconSize(control_icon_size)
        self._ui.close_button.setIcon(QIcon("resources/icons/close.svg"))

        app_icon_size = QSize(20, 20)

        self._ui.settings_button.setIconSize(app_icon_size)
        self._ui.settings_button.setIcon(QIcon("resources/icons/settings.svg"))

        self._ui.help_button.setIconSize(app_icon_size)
        self._ui.help_button.setIcon(QIcon("resources/icons/help.svg"))

        self._ui.icon_label.setPixmap(QPixmap("resources/icons/icon.png"))
        self._ui.icon_label.setScaledContents(True)
    
    def set_maximize_status(self, status: bool) -> None:
        self._ui.maximize_button.set_maximize_status(status)
    
    @property
    def ui(self) -> Ui_TitleBarLayout:
        return self._ui
