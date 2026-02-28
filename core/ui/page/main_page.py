from typing import Optional
from PySide6.QtWidgets import QWidget, QListWidgetItem
from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon, QPixmap
import time

from core.style.style_manager import load_stylesheet_from_file
from core.ui.page.backup_card import BackupCard
from core.ui.layout.main_page import Ui_MainPageLayout

class MainPage(QWidget):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        self._ui = Ui_MainPageLayout()
        self._ui.setupUi(self)

        backup_card = BackupCard("Резервная копия", "Пример карточки резервной копии", time.time(), 92452276341)
        list_item = QListWidgetItem()
        
        self._ui.backup_list_widget.addItem(list_item)
        self._ui.backup_list_widget.setItemWidget(list_item, backup_card) 

        load_stylesheet_from_file(self, "resources/styles/main_page.qss")

        self._ui.app_avatar_label.setPixmap(QPixmap("resources/icons/avatar.png"))
        self._ui.app_avatar_label.setScaledContents(True)

        sidebar_icon_size = QSize(35, 35)

        self._ui.create_backup_button.setIconSize(sidebar_icon_size)
        self._ui.create_backup_button.setIcon(QIcon("resources/icons/backup.svg"))

        self._ui.recover_backup_button.setIconSize(sidebar_icon_size)
        self._ui.recover_backup_button.setIcon(QIcon("resources/icons/recover.svg"))

        self._ui.backup_schedule_button.setIconSize(sidebar_icon_size)
        self._ui.backup_schedule_button.setIcon(QIcon("resources/icons/schedule.svg"))

        self._ui.backup_source_button.setIconSize(sidebar_icon_size)
        self._ui.backup_source_button.setIcon(QIcon("resources/icons/source.svg"))

        delete_icon_size = QSize(25, 25)

        self._ui.clear_button.setIconSize(delete_icon_size)
        self._ui.clear_button.setIcon(QIcon("resources/icons/trash.svg"))
    
    @property
    def ui(self) -> Ui_MainPageLayout:
        return self._ui
