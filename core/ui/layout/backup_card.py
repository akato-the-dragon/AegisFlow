# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'backup_card.ui'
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
    QSizePolicy, QVBoxLayout, QWidget)

from core.ui.object.button.icon_button import IconButton
from core.ui.object.button.text_button import TextButton

class Ui_BackupCardLayout(object):
    def setupUi(self, BackupCardLayout):
        if not BackupCardLayout.objectName():
            BackupCardLayout.setObjectName(u"BackupCardLayout")
        BackupCardLayout.resize(720, 110)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(BackupCardLayout.sizePolicy().hasHeightForWidth())
        BackupCardLayout.setSizePolicy(sizePolicy)
        BackupCardLayout.setMinimumSize(QSize(500, 110))
        BackupCardLayout.setMaximumSize(QSize(16777215, 110))
        self.backup_card_layout = QHBoxLayout(BackupCardLayout)
        self.backup_card_layout.setSpacing(0)
        self.backup_card_layout.setObjectName(u"backup_card_layout")
        self.backup_card_layout.setContentsMargins(0, 0, 0, 0)
        self.main_widget = QWidget(BackupCardLayout)
        self.main_widget.setObjectName(u"main_widget")
        self.main_layout = QHBoxLayout(self.main_widget)
        self.main_layout.setSpacing(10)
        self.main_layout.setObjectName(u"main_layout")
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.left_layout = QVBoxLayout()
        self.left_layout.setSpacing(5)
        self.left_layout.setObjectName(u"left_layout")
        self.name_label = QLabel(self.main_widget)
        self.name_label.setObjectName(u"name_label")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.name_label.sizePolicy().hasHeightForWidth())
        self.name_label.setSizePolicy(sizePolicy1)
        self.name_label.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)

        self.left_layout.addWidget(self.name_label)

        self.description_label = QLabel(self.main_widget)
        self.description_label.setObjectName(u"description_label")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.description_label.sizePolicy().hasHeightForWidth())
        self.description_label.setSizePolicy(sizePolicy2)
        self.description_label.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)

        self.left_layout.addWidget(self.description_label)

        self.bath_label = QLabel(self.main_widget)
        self.bath_label.setObjectName(u"bath_label")
        self.bath_label.setMinimumSize(QSize(0, 25))

        self.left_layout.addWidget(self.bath_label)


        self.main_layout.addLayout(self.left_layout)

        self.right_layout = QVBoxLayout()
        self.right_layout.setSpacing(10)
        self.right_layout.setObjectName(u"right_layout")
        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setSpacing(10)
        self.buttons_layout.setObjectName(u"buttons_layout")
        self.buttons_layout.setContentsMargins(75, -1, -1, -1)
        self.recover_button = TextButton(self.main_widget)
        self.recover_button.setObjectName(u"recover_button")
        self.recover_button.setMinimumSize(QSize(100, 35))
        self.recover_button.setMaximumSize(QSize(16777215, 35))
        self.recover_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.recover_button.setFocusPolicy(Qt.ClickFocus)

        self.buttons_layout.addWidget(self.recover_button)

        self.delete_button = IconButton(self.main_widget)
        self.delete_button.setObjectName(u"delete_button")
        sizePolicy.setHeightForWidth(self.delete_button.sizePolicy().hasHeightForWidth())
        self.delete_button.setSizePolicy(sizePolicy)
        self.delete_button.setMinimumSize(QSize(35, 35))
        self.delete_button.setMaximumSize(QSize(35, 35))
        self.delete_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.delete_button.setFocusPolicy(Qt.ClickFocus)

        self.buttons_layout.addWidget(self.delete_button)


        self.right_layout.addLayout(self.buttons_layout)

        self.bottom_layout = QHBoxLayout()
        self.bottom_layout.setSpacing(5)
        self.bottom_layout.setObjectName(u"bottom_layout")
        self.timestamp_label = QLabel(self.main_widget)
        self.timestamp_label.setObjectName(u"timestamp_label")
        self.timestamp_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.bottom_layout.addWidget(self.timestamp_label)

        self.separator_line = QFrame(self.main_widget)
        self.separator_line.setObjectName(u"separator_line")
        sizePolicy.setHeightForWidth(self.separator_line.sizePolicy().hasHeightForWidth())
        self.separator_line.setSizePolicy(sizePolicy)
        self.separator_line.setMinimumSize(QSize(0, 20))
        self.separator_line.setFrameShape(QFrame.Shape.VLine)
        self.separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.bottom_layout.addWidget(self.separator_line)

        self.size_label = QLabel(self.main_widget)
        self.size_label.setObjectName(u"size_label")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.size_label.sizePolicy().hasHeightForWidth())
        self.size_label.setSizePolicy(sizePolicy3)
        self.size_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.bottom_layout.addWidget(self.size_label)


        self.right_layout.addLayout(self.bottom_layout)


        self.main_layout.addLayout(self.right_layout)


        self.backup_card_layout.addWidget(self.main_widget)


        self.retranslateUi(BackupCardLayout)

        QMetaObject.connectSlotsByName(BackupCardLayout)
    # setupUi

    def retranslateUi(self, BackupCardLayout):
        self.name_label.setText(QCoreApplication.translate("BackupCardLayout", u"<backup_name>", None))
        self.description_label.setText(QCoreApplication.translate("BackupCardLayout", u"<backup_description>", None))
        self.bath_label.setText(QCoreApplication.translate("BackupCardLayout", u"<path>", None))
        self.recover_button.setText(QCoreApplication.translate("BackupCardLayout", u"\u0412\u043e\u0441\u0441\u0442\u0430\u043d\u043e\u0432\u0438\u0442\u044c", None))
        self.delete_button.setText("")
        self.timestamp_label.setText(QCoreApplication.translate("BackupCardLayout", u"<backup_timestamp>", None))
        self.size_label.setText(QCoreApplication.translate("BackupCardLayout", u"<backup_size>", None))
        pass
    # retranslateUi

