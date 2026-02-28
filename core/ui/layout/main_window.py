# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QMainWindow,
    QMenu, QMenuBar, QSizePolicy, QStackedWidget,
    QVBoxLayout, QWidget)

from core.ui.object.button.text_button import TextButton

class Ui_MainWindowlayout(object):
    def setupUi(self, MainWindowlayout):
        if not MainWindowlayout.objectName():
            MainWindowlayout.setObjectName(u"MainWindowlayout")
        MainWindowlayout.resize(1000, 600)
        self.main_action = QAction(MainWindowlayout)
        self.main_action.setObjectName(u"main_action")
        self.settings_action = QAction(MainWindowlayout)
        self.settings_action.setObjectName(u"settings_action")
        self.close_action = QAction(MainWindowlayout)
        self.close_action.setObjectName(u"close_action")
        self.help_action = QAction(MainWindowlayout)
        self.help_action.setObjectName(u"help_action")
        self.github_action = QAction(MainWindowlayout)
        self.github_action.setObjectName(u"github_action")
        self.create_action = QAction(MainWindowlayout)
        self.create_action.setObjectName(u"create_action")
        self.recover_action = QAction(MainWindowlayout)
        self.recover_action.setObjectName(u"recover_action")
        self.action_18 = QAction(MainWindowlayout)
        self.action_18.setObjectName(u"action_18")
        self.action_20 = QAction(MainWindowlayout)
        self.action_20.setObjectName(u"action_20")
        self.action_21 = QAction(MainWindowlayout)
        self.action_21.setObjectName(u"action_21")
        self.action_22 = QAction(MainWindowlayout)
        self.action_22.setObjectName(u"action_22")
        self.source_action = QAction(MainWindowlayout)
        self.source_action.setObjectName(u"source_action")
        self.schedule_action = QAction(MainWindowlayout)
        self.schedule_action.setObjectName(u"schedule_action")
        self.main_widget = QWidget(MainWindowlayout)
        self.main_widget.setObjectName(u"main_widget")
        self.main_layout = QVBoxLayout(self.main_widget)
        self.main_layout.setSpacing(0)
        self.main_layout.setObjectName(u"main_layout")
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.stacked_widget = QStackedWidget(self.main_widget)
        self.stacked_widget.setObjectName(u"stacked_widget")
        self.empty_page = QWidget()
        self.empty_page.setObjectName(u"empty_page")
        self.verticalLayout = QVBoxLayout(self.empty_page)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.centered_widget = QWidget(self.empty_page)
        self.centered_widget.setObjectName(u"centered_widget")
        self.centered_layout = QVBoxLayout(self.centered_widget)
        self.centered_layout.setSpacing(30)
        self.centered_layout.setObjectName(u"centered_layout")
        self.centered_layout.setContentsMargins(45, 45, 45, 45)
        self.tip_label = QLabel(self.centered_widget)
        self.tip_label.setObjectName(u"tip_label")
        self.tip_label.setAlignment(Qt.AlignCenter)

        self.centered_layout.addWidget(self.tip_label)

        self.main_button = TextButton(self.centered_widget)
        self.main_button.setObjectName(u"main_button")

        self.centered_layout.addWidget(self.main_button)


        self.verticalLayout.addWidget(self.centered_widget, 0, Qt.AlignHCenter|Qt.AlignVCenter)

        self.stacked_widget.addWidget(self.empty_page)

        self.main_layout.addWidget(self.stacked_widget)

        self.bottom_widget = QWidget(self.main_widget)
        self.bottom_widget.setObjectName(u"bottom_widget")
        self.bottom_layout = QHBoxLayout(self.bottom_widget)
        self.bottom_layout.setSpacing(10)
        self.bottom_layout.setObjectName(u"bottom_layout")
        self.bottom_layout.setContentsMargins(10, 10, 10, 10)
        self.update_label = QLabel(self.bottom_widget)
        self.update_label.setObjectName(u"update_label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.update_label.sizePolicy().hasHeightForWidth())
        self.update_label.setSizePolicy(sizePolicy)

        self.bottom_layout.addWidget(self.update_label)

        self.skip_button = TextButton(self.bottom_widget)
        self.skip_button.setObjectName(u"skip_button")

        self.bottom_layout.addWidget(self.skip_button)

        self.update_button = TextButton(self.bottom_widget)
        self.update_button.setObjectName(u"update_button")

        self.bottom_layout.addWidget(self.update_button)


        self.main_layout.addWidget(self.bottom_widget)

        MainWindowlayout.setCentralWidget(self.main_widget)
        self.menu_bar = QMenuBar(MainWindowlayout)
        self.menu_bar.setObjectName(u"menu_bar")
        self.menu_bar.setGeometry(QRect(0, 0, 1000, 21))
        self.main_menu = QMenu(self.menu_bar)
        self.main_menu.setObjectName(u"main_menu")
        self.help_menu = QMenu(self.menu_bar)
        self.help_menu.setObjectName(u"help_menu")
        self.backup_menu = QMenu(self.menu_bar)
        self.backup_menu.setObjectName(u"backup_menu")
        MainWindowlayout.setMenuBar(self.menu_bar)

        self.menu_bar.addAction(self.main_menu.menuAction())
        self.menu_bar.addAction(self.backup_menu.menuAction())
        self.menu_bar.addAction(self.help_menu.menuAction())
        self.main_menu.addAction(self.main_action)
        self.main_menu.addSeparator()
        self.main_menu.addAction(self.settings_action)
        self.main_menu.addSeparator()
        self.main_menu.addAction(self.close_action)
        self.help_menu.addAction(self.help_action)
        self.help_menu.addSeparator()
        self.help_menu.addAction(self.github_action)
        self.backup_menu.addAction(self.create_action)
        self.backup_menu.addAction(self.recover_action)
        self.backup_menu.addSeparator()
        self.backup_menu.addAction(self.schedule_action)
        self.backup_menu.addAction(self.source_action)

        self.retranslateUi(MainWindowlayout)

        QMetaObject.connectSlotsByName(MainWindowlayout)
    # setupUi

    def retranslateUi(self, MainWindowlayout):
        self.main_action.setText(QCoreApplication.translate("MainWindowlayout", u"\u0413\u043b\u0430\u0432\u043d\u0430\u044f", None))
        self.settings_action.setText(QCoreApplication.translate("MainWindowlayout", u"\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438", None))
        self.close_action.setText(QCoreApplication.translate("MainWindowlayout", u"\u0417\u0430\u043a\u0440\u044b\u0442\u044c", None))
        self.help_action.setText(QCoreApplication.translate("MainWindowlayout", u"\u0421\u043f\u0440\u0430\u0432\u043a\u0430", None))
        self.github_action.setText(QCoreApplication.translate("MainWindowlayout", u"Github", None))
        self.create_action.setText(QCoreApplication.translate("MainWindowlayout", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c", None))
        self.recover_action.setText(QCoreApplication.translate("MainWindowlayout", u"\u0412\u043e\u0441\u0441\u0442\u0430\u043d\u043e\u0432\u0438\u0442\u044c", None))
        self.action_18.setText(QCoreApplication.translate("MainWindowlayout", u"\u041d\u0430\u0441\u0442\u0440\u043e\u0438\u0442\u044c", None))
        self.action_20.setText(QCoreApplication.translate("MainWindowlayout", u"\u0421\u0431\u0440\u043e\u0441\u0438\u0442\u044c", None))
        self.action_21.setText(QCoreApplication.translate("MainWindowlayout", u"\u041d\u0430\u0441\u0442\u0440\u043e\u0438\u0442\u044c", None))
        self.action_22.setText(QCoreApplication.translate("MainWindowlayout", u"\u0421\u0431\u0440\u043e\u0441\u0438\u0442\u044c", None))
        self.source_action.setText(QCoreApplication.translate("MainWindowlayout", u"\u0418\u0441\u0442\u043e\u0447\u043d\u0438\u043a", None))
        self.schedule_action.setText(QCoreApplication.translate("MainWindowlayout", u"\u0420\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.tip_label.setText(QCoreApplication.translate("MainWindowlayout", u"\u041e\u0442\u043a\u0440\u044b\u0442\u043e \u043f\u0443\u0441\u0442\u043e\u0435 \u043e\u043a\u043d\u043e!", None))
        self.main_button.setText(QCoreApplication.translate("MainWindowlayout", u"\u041d\u0430 \u0433\u043b\u0430\u0432\u043d\u0443\u044e", None))
        self.update_label.setText(QCoreApplication.translate("MainWindowlayout", u"\u0414\u043e\u0441\u0442\u0443\u043f\u043d\u0430 \u043d\u043e\u0432\u0430\u044f \u0432\u0435\u0440\u0441\u0438\u044f!", None))
        self.skip_button.setText(QCoreApplication.translate("MainWindowlayout", u"\u041f\u0440\u043e\u043f\u0443\u0441\u0442\u0438\u0442\u044c", None))
        self.update_button.setText(QCoreApplication.translate("MainWindowlayout", u"\u0423\u0441\u0442\u0430\u043d\u043e\u0432\u0438\u0442\u044c", None))
        self.main_menu.setTitle(QCoreApplication.translate("MainWindowlayout", u"\u0413\u043b\u0430\u0432\u043d\u0430\u044f", None))
        self.help_menu.setTitle(QCoreApplication.translate("MainWindowlayout", u"\u0421\u043f\u0440\u0430\u0432\u043a\u0430", None))
        self.backup_menu.setTitle(QCoreApplication.translate("MainWindowlayout", u"\u0420\u0435\u0437\u0435\u0440\u0432\u043d\u0430\u044f \u043a\u043e\u043f\u0438\u044f", None))
        pass
    # retranslateUi

