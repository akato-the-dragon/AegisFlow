from PySide6.QtWidgets import QApplication
from core.meta import NAME, DEVELOPMENT_BUILD
from PySide6.QtNetwork import QLocalServer, QLocalSocket
import sys

from core.style.font_loader import load_fonts_from_directory

from core.ui.page.main_window import MainWindow

import resources.qresources.fonts

if __name__ == "__main__":
    socket = QLocalSocket()
    socket.connectToServer(NAME)
    if socket.waitForConnected(100):
        sys.exit(1)

    server = QLocalServer()
    server.listen(NAME)

    application = QApplication()
    application.setStyle("Windows")

    load_fonts_from_directory(":/fonts")

    loading_window = MainWindow()
    loading_window.show()

    sys.exit(application.exec())
