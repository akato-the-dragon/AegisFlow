from typing import Optional
from PySide6.QtCore import QEvent
from PySide6.QtWidgets import QWidget, QMenuBar
from qframelesswindow import FramelessMainWindow
import webbrowser

from core.style.style_manager import load_stylesheet_from_file

from core.ui.page.title_bar import TitleBar

from core.ui.page.main_page import MainPage
from core.ui.page.help_page import HelpPage
from core.ui.page.settings_page import SettingsPage

from core.ui.page.source_popup import SourcePopup

from core.ui.layout.main_window import Ui_MainWindowlayout


class MainWindow(FramelessMainWindow):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        # Title bar
        self._title_bar = TitleBar(self)
        self.setTitleBar(self._title_bar)
        
        # Ui
        self._ui = Ui_MainWindowlayout()
        self._ui.setupUi(self)

        # Main page
        self._main_page = MainPage(self)
        self._ui.stacked_widget.addWidget(self._main_page)

        # Settings page
        self._settings_page = SettingsPage(self)
        self._ui.stacked_widget.addWidget(self._settings_page)

        # Help page
        self._help_page = HelpPage(self)
        self._ui.stacked_widget.addWidget(self._help_page)

        # Source popup
        self._source_popup = SourcePopup(self)
        self._source_popup.close()

        self.set_page(1)

        # Menu bar
        self.menuBar().hide()
        old_menu_bar = self._ui.menu_bar
        new_menu_bar = QMenuBar(self._ui.main_widget)

        for action in old_menu_bar.actions():
            new_menu_bar.addAction(action)

        self._ui.main_layout.insertWidget(0, new_menu_bar)

        title_bar_height = self._title_bar.height()
        self._ui.main_layout.setContentsMargins(0, title_bar_height, 0, 0)

        self._ui.bottom_widget.hide()

        # Connect actions
        self._ui.main_action.triggered.connect(lambda: self.set_page(1))
        self._ui.settings_action.triggered.connect(lambda: self.set_page(2))
        self._ui.close_action.triggered.connect(self.window().close)

        self._ui.help_action.triggered.connect(lambda: self.set_page(3))
        self._ui.github_action.triggered.connect(self.show_github_page)

        # Connect buttons
        self._ui.main_button.clicked.connect(lambda: self.set_page(1))

        self._title_bar.ui.settings_button.clicked.connect(lambda: self.set_page(2))
        self._title_bar.ui.help_button.clicked.connect(lambda: self.set_page(3))

        self._main_page.ui.backup_source_button.clicked.connect(self._source_popup.open)

        load_stylesheet_from_file(self, "resources/styles/main_window.qss")

        self._title_bar.raise_()
    
    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.WindowStateChange:
            self._title_bar.set_maximize_status(self.isMaximized())
        super().changeEvent(event)
    
    def set_page(self, index: int) -> None:
        self._ui.stacked_widget.setCurrentIndex(index)
    
    def show_github_page(self) -> None:
        with open("resources/content/github") as file:
            webbrowser.open(file.read())
