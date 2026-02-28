# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_page.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QListWidget, QListWidgetItem, QSizePolicy, QSpacerItem,
    QTextEdit, QVBoxLayout, QWidget)

from core.ui.object.button.icon_button import IconButton

class Ui_MainPageLayout(object):
    def setupUi(self, MainPageLayout):
        if not MainPageLayout.objectName():
            MainPageLayout.setObjectName(u"MainPageLayout")
        MainPageLayout.resize(1000, 600)
        self.main_page_layout = QVBoxLayout(MainPageLayout)
        self.main_page_layout.setSpacing(15)
        self.main_page_layout.setObjectName(u"main_page_layout")
        self.main_page_layout.setContentsMargins(15, 15, 15, 15)
        self.main_layout = QHBoxLayout()
        self.main_layout.setSpacing(15)
        self.main_layout.setObjectName(u"main_layout")
        self.sidebar_widget = QWidget(MainPageLayout)
        self.sidebar_widget.setObjectName(u"sidebar_widget")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.sidebar_widget.sizePolicy().hasHeightForWidth())
        self.sidebar_widget.setSizePolicy(sizePolicy)
        self.sidebar_layout = QVBoxLayout(self.sidebar_widget)
        self.sidebar_layout.setSpacing(5)
        self.sidebar_layout.setObjectName(u"sidebar_layout")
        self.sidebar_layout.setContentsMargins(10, 10, 10, 10)
        self.app_avatar_label = QLabel(self.sidebar_widget)
        self.app_avatar_label.setObjectName(u"app_avatar_label")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.app_avatar_label.sizePolicy().hasHeightForWidth())
        self.app_avatar_label.setSizePolicy(sizePolicy1)
        self.app_avatar_label.setMinimumSize(QSize(55, 36))
        self.app_avatar_label.setMaximumSize(QSize(55, 36))

        self.sidebar_layout.addWidget(self.app_avatar_label)

        self.sidebar_separator_line = QFrame(self.sidebar_widget)
        self.sidebar_separator_line.setObjectName(u"sidebar_separator_line")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.sidebar_separator_line.sizePolicy().hasHeightForWidth())
        self.sidebar_separator_line.setSizePolicy(sizePolicy2)
        self.sidebar_separator_line.setMinimumSize(QSize(40, 0))
        self.sidebar_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.sidebar_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.sidebar_layout.addWidget(self.sidebar_separator_line, 0, Qt.AlignHCenter)

        self.create_backup_button = IconButton(self.sidebar_widget)
        self.create_backup_button.setObjectName(u"create_backup_button")
        sizePolicy2.setHeightForWidth(self.create_backup_button.sizePolicy().hasHeightForWidth())
        self.create_backup_button.setSizePolicy(sizePolicy2)
        self.create_backup_button.setMinimumSize(QSize(55, 55))
        self.create_backup_button.setMaximumSize(QSize(55, 55))

        self.sidebar_layout.addWidget(self.create_backup_button)

        self.recover_backup_button = IconButton(self.sidebar_widget)
        self.recover_backup_button.setObjectName(u"recover_backup_button")
        sizePolicy2.setHeightForWidth(self.recover_backup_button.sizePolicy().hasHeightForWidth())
        self.recover_backup_button.setSizePolicy(sizePolicy2)
        self.recover_backup_button.setMinimumSize(QSize(55, 55))
        self.recover_backup_button.setMaximumSize(QSize(55, 55))

        self.sidebar_layout.addWidget(self.recover_backup_button)

        self.backup_schedule_button = IconButton(self.sidebar_widget)
        self.backup_schedule_button.setObjectName(u"backup_schedule_button")
        sizePolicy2.setHeightForWidth(self.backup_schedule_button.sizePolicy().hasHeightForWidth())
        self.backup_schedule_button.setSizePolicy(sizePolicy2)
        self.backup_schedule_button.setMinimumSize(QSize(55, 55))
        self.backup_schedule_button.setMaximumSize(QSize(55, 55))

        self.sidebar_layout.addWidget(self.backup_schedule_button)

        self.backup_source_button = IconButton(self.sidebar_widget)
        self.backup_source_button.setObjectName(u"backup_source_button")
        sizePolicy2.setHeightForWidth(self.backup_source_button.sizePolicy().hasHeightForWidth())
        self.backup_source_button.setSizePolicy(sizePolicy2)
        self.backup_source_button.setMinimumSize(QSize(55, 55))
        self.backup_source_button.setMaximumSize(QSize(55, 55))

        self.sidebar_layout.addWidget(self.backup_source_button)

        self.sidebar_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.sidebar_layout.addItem(self.sidebar_spacer)


        self.main_layout.addWidget(self.sidebar_widget)

        self.backup_widget = QWidget(MainPageLayout)
        self.backup_widget.setObjectName(u"backup_widget")
        self.backup_layout = QVBoxLayout(self.backup_widget)
        self.backup_layout.setSpacing(10)
        self.backup_layout.setObjectName(u"backup_layout")
        self.backup_layout.setContentsMargins(10, 10, 10, 10)
        self.backup_title_layout = QVBoxLayout()
        self.backup_title_layout.setSpacing(5)
        self.backup_title_layout.setObjectName(u"backup_title_layout")
        self.backup_title_label = QLabel(self.backup_widget)
        self.backup_title_label.setObjectName(u"backup_title_label")

        self.backup_title_layout.addWidget(self.backup_title_label)

        self.backup_separator_line = QFrame(self.backup_widget)
        self.backup_separator_line.setObjectName(u"backup_separator_line")
        self.backup_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.backup_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.backup_title_layout.addWidget(self.backup_separator_line)


        self.backup_layout.addLayout(self.backup_title_layout)

        self.backup_list_widget = QListWidget(self.backup_widget)
        self.backup_list_widget.setObjectName(u"backup_list_widget")
        self.backup_list_widget.setFrameShape(QFrame.NoFrame)
        self.backup_list_widget.setFrameShadow(QFrame.Sunken)

        self.backup_layout.addWidget(self.backup_list_widget)

        self.backup_list_count = QLabel(self.backup_widget)
        self.backup_list_count.setObjectName(u"backup_list_count")
        self.backup_list_count.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.backup_layout.addWidget(self.backup_list_count)


        self.main_layout.addWidget(self.backup_widget)

        self.main_layout.setStretch(0, 1)
        self.main_layout.setStretch(1, 1)

        self.main_page_layout.addLayout(self.main_layout)

        self.journal_widget = QWidget(MainPageLayout)
        self.journal_widget.setObjectName(u"journal_widget")
        self.journal_widget.setMaximumSize(QSize(16777215, 350))
        self.journal_layout = QVBoxLayout(self.journal_widget)
        self.journal_layout.setSpacing(10)
        self.journal_layout.setObjectName(u"journal_layout")
        self.journal_layout.setContentsMargins(10, 10, 10, 10)
        self.journal_header_layout = QHBoxLayout()
        self.journal_header_layout.setSpacing(5)
        self.journal_header_layout.setObjectName(u"journal_header_layout")
        self.journal_header_layout.setContentsMargins(0, 0, -1, -1)
        self.journal_content_layout = QVBoxLayout()
        self.journal_content_layout.setSpacing(5)
        self.journal_content_layout.setObjectName(u"journal_content_layout")
        self.journal_title_label = QLabel(self.journal_widget)
        self.journal_title_label.setObjectName(u"journal_title_label")

        self.journal_content_layout.addWidget(self.journal_title_label)

        self.journal_separator_line = QFrame(self.journal_widget)
        self.journal_separator_line.setObjectName(u"journal_separator_line")
        self.journal_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.journal_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.journal_content_layout.addWidget(self.journal_separator_line)


        self.journal_header_layout.addLayout(self.journal_content_layout)

        self.clear_button = IconButton(self.journal_widget)
        self.clear_button.setObjectName(u"clear_button")
        sizePolicy2.setHeightForWidth(self.clear_button.sizePolicy().hasHeightForWidth())
        self.clear_button.setSizePolicy(sizePolicy2)
        self.clear_button.setMinimumSize(QSize(35, 35))
        self.clear_button.setMaximumSize(QSize(35, 35))

        self.journal_header_layout.addWidget(self.clear_button)


        self.journal_layout.addLayout(self.journal_header_layout)

        self.journal_text_edit = QTextEdit(self.journal_widget)
        self.journal_text_edit.setObjectName(u"journal_text_edit")
        self.journal_text_edit.setFrameShape(QFrame.NoFrame)
        self.journal_text_edit.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.journal_text_edit.setReadOnly(True)

        self.journal_layout.addWidget(self.journal_text_edit)


        self.main_page_layout.addWidget(self.journal_widget)

        self.main_page_layout.setStretch(0, 3)
        self.main_page_layout.setStretch(1, 2)

        self.retranslateUi(MainPageLayout)

        QMetaObject.connectSlotsByName(MainPageLayout)
    # setupUi

    def retranslateUi(self, MainPageLayout):
        self.app_avatar_label.setText("")
        self.create_backup_button.setText("")
        self.recover_backup_button.setText("")
        self.backup_schedule_button.setText("")
        self.backup_source_button.setText("")
        self.backup_title_label.setText(QCoreApplication.translate("MainPageLayout", u"\u0420\u0435\u0437\u0435\u0440\u0432\u043d\u044b\u0435 \u043a\u043e\u043f\u0438\u0438", None))
        self.backup_list_count.setText(QCoreApplication.translate("MainPageLayout", u"\u042d\u043b\u0435\u043c\u0435\u043d\u0442\u043e\u0432: <items_count>", None))
        self.journal_title_label.setText(QCoreApplication.translate("MainPageLayout", u"\u0416\u0443\u0440\u043d\u0430\u043b", None))
        self.clear_button.setText("")
        self.journal_text_edit.setPlaceholderText(QCoreApplication.translate("MainPageLayout", u"\u0421\u0435\u0439\u0447\u0430\u0441 \u0437\u0434\u0435\u0441\u044c \u043d\u0438\u0447\u0435\u0433\u043e \u043d\u0435\u0442.", None))
        pass
    # retranslateUi

