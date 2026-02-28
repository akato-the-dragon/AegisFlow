# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'new_backup_popup.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_NewBackupPopupLayout(object):
    def setupUi(self, NewBackupPopupLayout):
        if not NewBackupPopupLayout.objectName():
            NewBackupPopupLayout.setObjectName(u"NewBackupPopupLayout")
        NewBackupPopupLayout.resize(600, 250)
        NewBackupPopupLayout.setMinimumSize(QSize(600, 250))
        self.new_backup_popup_layout = QVBoxLayout(NewBackupPopupLayout)
        self.new_backup_popup_layout.setSpacing(10)
        self.new_backup_popup_layout.setObjectName(u"new_backup_popup_layout")
        self.new_backup_popup_layout.setContentsMargins(15, 15, 15, 15)
        self.title_layout = QVBoxLayout()
        self.title_layout.setSpacing(5)
        self.title_layout.setObjectName(u"title_layout")
        self.title_label = QLabel(NewBackupPopupLayout)
        self.title_label.setObjectName(u"title_label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.title_label.sizePolicy().hasHeightForWidth())
        self.title_label.setSizePolicy(sizePolicy)

        self.title_layout.addWidget(self.title_label)

        self.separator_line = QFrame(NewBackupPopupLayout)
        self.separator_line.setObjectName(u"separator_line")
        self.separator_line.setFrameShape(QFrame.Shape.HLine)
        self.separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.title_layout.addWidget(self.separator_line)


        self.new_backup_popup_layout.addLayout(self.title_layout)

        self.content_widget = QWidget(NewBackupPopupLayout)
        self.content_widget.setObjectName(u"content_widget")
        self.content_layout = QGridLayout(self.content_widget)
        self.content_layout.setSpacing(10)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(60, 10, 60, 10)
        self.name_line_edit = QLineEdit(self.content_widget)
        self.name_line_edit.setObjectName(u"name_line_edit")
        self.name_line_edit.setMinimumSize(QSize(0, 25))

        self.content_layout.addWidget(self.name_line_edit, 0, 1, 1, 1)

        self.spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.content_layout.addItem(self.spacer, 3, 1, 1, 1)

        self.description_label = QLabel(self.content_widget)
        self.description_label.setObjectName(u"description_label")
        self.description_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.content_layout.addWidget(self.description_label, 1, 0, 1, 1)

        self.description_line_edit = QLineEdit(self.content_widget)
        self.description_line_edit.setObjectName(u"description_line_edit")
        self.description_line_edit.setMinimumSize(QSize(0, 25))

        self.content_layout.addWidget(self.description_line_edit, 1, 1, 1, 1)

        self.name_label = QLabel(self.content_widget)
        self.name_label.setObjectName(u"name_label")
        self.name_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.content_layout.addWidget(self.name_label, 0, 0, 1, 1)

        self.error_label = QLabel(self.content_widget)
        self.error_label.setObjectName(u"error_label")

        self.content_layout.addWidget(self.error_label, 2, 1, 1, 1)


        self.new_backup_popup_layout.addWidget(self.content_widget)

        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setSpacing(10)
        self.buttons_layout.setObjectName(u"buttons_layout")
        self.buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)

        self.buttons_layout.addItem(self.buttons_spacer)

        self.cancel_button = QPushButton(NewBackupPopupLayout)
        self.cancel_button.setObjectName(u"cancel_button")
        self.cancel_button.setMinimumSize(QSize(0, 30))

        self.buttons_layout.addWidget(self.cancel_button)

        self.create_button = QPushButton(NewBackupPopupLayout)
        self.create_button.setObjectName(u"create_button")
        self.create_button.setMinimumSize(QSize(0, 30))

        self.buttons_layout.addWidget(self.create_button)

        self.buttons_layout.setStretch(0, 5)
        self.buttons_layout.setStretch(1, 1)
        self.buttons_layout.setStretch(2, 2)

        self.new_backup_popup_layout.addLayout(self.buttons_layout)

        self.new_backup_popup_layout.setStretch(1, 1)

        self.retranslateUi(NewBackupPopupLayout)

        QMetaObject.connectSlotsByName(NewBackupPopupLayout)
    # setupUi

    def retranslateUi(self, NewBackupPopupLayout):
        self.title_label.setText(QCoreApplication.translate("NewBackupPopupLayout", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0440\u0435\u0437\u0435\u0440\u0432\u043d\u0443\u044e \u043a\u043e\u043f\u0438\u044e", None))
        self.description_label.setText(QCoreApplication.translate("NewBackupPopupLayout", u"\u0417\u0430\u043c\u0435\u0442\u043a\u0430:", None))
        self.name_label.setText(QCoreApplication.translate("NewBackupPopupLayout", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435:", None))
        self.error_label.setText(QCoreApplication.translate("NewBackupPopupLayout", u"<error>", None))
        self.cancel_button.setText(QCoreApplication.translate("NewBackupPopupLayout", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
        self.create_button.setText(QCoreApplication.translate("NewBackupPopupLayout", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c", None))
        pass
    # retranslateUi

