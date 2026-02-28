# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'source_popup.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QRadioButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_SourcePopupLayout(object):
    def setupUi(self, SourcePopupLayout):
        if not SourcePopupLayout.objectName():
            SourcePopupLayout.setObjectName(u"SourcePopupLayout")
        SourcePopupLayout.resize(700, 400)
        SourcePopupLayout.setMinimumSize(QSize(700, 400))
        self.source_popup_layout = QVBoxLayout(SourcePopupLayout)
        self.source_popup_layout.setSpacing(15)
        self.source_popup_layout.setObjectName(u"source_popup_layout")
        self.source_popup_layout.setContentsMargins(15, 15, 15, 15)
        self.title_layout = QVBoxLayout()
        self.title_layout.setSpacing(10)
        self.title_layout.setObjectName(u"title_layout")
        self.title_label = QLabel(SourcePopupLayout)
        self.title_label.setObjectName(u"title_label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.title_label.sizePolicy().hasHeightForWidth())
        self.title_label.setSizePolicy(sizePolicy)

        self.title_layout.addWidget(self.title_label)

        self.title_separator_line = QFrame(SourcePopupLayout)
        self.title_separator_line.setObjectName(u"title_separator_line")
        self.title_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.title_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.title_layout.addWidget(self.title_separator_line)


        self.source_popup_layout.addLayout(self.title_layout)

        self.main_layout = QHBoxLayout()
        self.main_layout.setSpacing(10)
        self.main_layout.setObjectName(u"main_layout")
        self.database_widget = QWidget(SourcePopupLayout)
        self.database_widget.setObjectName(u"database_widget")
        self.database_layout = QVBoxLayout(self.database_widget)
        self.database_layout.setSpacing(5)
        self.database_layout.setObjectName(u"database_layout")
        self.database_layout.setContentsMargins(10, 10, 10, 10)
        self.database_title_layout = QHBoxLayout()
        self.database_title_layout.setSpacing(5)
        self.database_title_layout.setObjectName(u"database_title_layout")
        self.database_title_layout.setContentsMargins(5, 5, 5, 5)
        self.database_title_label = QLabel(self.database_widget)
        self.database_title_label.setObjectName(u"database_title_label")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.database_title_label.sizePolicy().hasHeightForWidth())
        self.database_title_label.setSizePolicy(sizePolicy1)

        self.database_title_layout.addWidget(self.database_title_label)

        self.database_radio_button = QRadioButton(self.database_widget)
        self.database_radio_button.setObjectName(u"database_radio_button")

        self.database_title_layout.addWidget(self.database_radio_button)


        self.database_layout.addLayout(self.database_title_layout)

        self.database_separator_line = QFrame(self.database_widget)
        self.database_separator_line.setObjectName(u"database_separator_line")
        self.database_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.database_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.database_layout.addWidget(self.database_separator_line)

        self.database_content_layout = QGridLayout()
        self.database_content_layout.setSpacing(10)
        self.database_content_layout.setObjectName(u"database_content_layout")
        self.database_password_label = QLabel(self.database_widget)
        self.database_password_label.setObjectName(u"database_password_label")
        self.database_password_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.database_content_layout.addWidget(self.database_password_label, 4, 0, 1, 1)

        self.database_user_label = QLabel(self.database_widget)
        self.database_user_label.setObjectName(u"database_user_label")
        self.database_user_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.database_content_layout.addWidget(self.database_user_label, 3, 0, 1, 1)

        self.database_line_edit = QLineEdit(self.database_widget)
        self.database_line_edit.setObjectName(u"database_line_edit")
        self.database_line_edit.setMinimumSize(QSize(0, 25))

        self.database_content_layout.addWidget(self.database_line_edit, 5, 1, 1, 1)

        self.database_label = QLabel(self.database_widget)
        self.database_label.setObjectName(u"database_label")
        self.database_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.database_content_layout.addWidget(self.database_label, 5, 0, 1, 1)

        self.database_password_line_edit = QLineEdit(self.database_widget)
        self.database_password_line_edit.setObjectName(u"database_password_line_edit")
        self.database_password_line_edit.setMinimumSize(QSize(0, 25))
        self.database_password_line_edit.setFrame(True)
        self.database_password_line_edit.setEchoMode(QLineEdit.Password)

        self.database_content_layout.addWidget(self.database_password_line_edit, 4, 1, 1, 1)

        self.database_user_line_edit = QLineEdit(self.database_widget)
        self.database_user_line_edit.setObjectName(u"database_user_line_edit")
        self.database_user_line_edit.setMinimumSize(QSize(0, 25))

        self.database_content_layout.addWidget(self.database_user_line_edit, 3, 1, 1, 1)

        self.database_address_label = QLabel(self.database_widget)
        self.database_address_label.setObjectName(u"database_address_label")
        self.database_address_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.database_content_layout.addWidget(self.database_address_label, 2, 0, 1, 1)

        self.database_type_combo_box = QComboBox(self.database_widget)
        self.database_type_combo_box.setObjectName(u"database_type_combo_box")
        self.database_type_combo_box.setMinimumSize(QSize(0, 25))

        self.database_content_layout.addWidget(self.database_type_combo_box, 0, 1, 1, 1)

        self.database_address_line_edit = QLineEdit(self.database_widget)
        self.database_address_line_edit.setObjectName(u"database_address_line_edit")
        self.database_address_line_edit.setMinimumSize(QSize(0, 25))

        self.database_content_layout.addWidget(self.database_address_line_edit, 2, 1, 1, 1)

        self.database_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.database_content_layout.addItem(self.database_spacer, 6, 1, 1, 1)

        self.database_separator_spacer = QSpacerItem(0, 30, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.database_content_layout.addItem(self.database_separator_spacer, 1, 1, 1, 1)

        self.show_password_button = QPushButton(self.database_widget)
        self.show_password_button.setObjectName(u"show_password_button")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.show_password_button.sizePolicy().hasHeightForWidth())
        self.show_password_button.setSizePolicy(sizePolicy2)
        self.show_password_button.setMinimumSize(QSize(25, 25))
        self.show_password_button.setMaximumSize(QSize(25, 25))
        self.show_password_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.show_password_button.setFocusPolicy(Qt.ClickFocus)

        self.database_content_layout.addWidget(self.show_password_button, 4, 2, 1, 1)

        self.database_type_label = QLabel(self.database_widget)
        self.database_type_label.setObjectName(u"database_type_label")
        self.database_type_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.database_content_layout.addWidget(self.database_type_label, 0, 0, 1, 1)


        self.database_layout.addLayout(self.database_content_layout)

        self.database_layout.setStretch(2, 1)

        self.main_layout.addWidget(self.database_widget)

        self.right_layout = QVBoxLayout()
        self.right_layout.setSpacing(10)
        self.right_layout.setObjectName(u"right_layout")
        self.script_widget = QWidget(SourcePopupLayout)
        self.script_widget.setObjectName(u"script_widget")
        self.script_layout = QVBoxLayout(self.script_widget)
        self.script_layout.setSpacing(5)
        self.script_layout.setObjectName(u"script_layout")
        self.script_layout.setContentsMargins(10, 10, 10, 10)
        self.script_title_layout = QHBoxLayout()
        self.script_title_layout.setSpacing(5)
        self.script_title_layout.setObjectName(u"script_title_layout")
        self.script_title_layout.setContentsMargins(5, 5, 5, 5)
        self.script_title_label = QLabel(self.script_widget)
        self.script_title_label.setObjectName(u"script_title_label")
        sizePolicy1.setHeightForWidth(self.script_title_label.sizePolicy().hasHeightForWidth())
        self.script_title_label.setSizePolicy(sizePolicy1)

        self.script_title_layout.addWidget(self.script_title_label)

        self.script_radio_button = QRadioButton(self.script_widget)
        self.script_radio_button.setObjectName(u"script_radio_button")

        self.script_title_layout.addWidget(self.script_radio_button)


        self.script_layout.addLayout(self.script_title_layout)

        self.script_separator_line = QFrame(self.script_widget)
        self.script_separator_line.setObjectName(u"script_separator_line")
        self.script_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.script_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.script_layout.addWidget(self.script_separator_line)

        self.script_content_layout = QGridLayout()
        self.script_content_layout.setObjectName(u"script_content_layout")
        self.script_backup_label = QLabel(self.script_widget)
        self.script_backup_label.setObjectName(u"script_backup_label")
        self.script_backup_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.script_content_layout.addWidget(self.script_backup_label, 0, 0, 1, 1)

        self.script_recover_line_edit = QLineEdit(self.script_widget)
        self.script_recover_line_edit.setObjectName(u"script_recover_line_edit")
        self.script_recover_line_edit.setMinimumSize(QSize(0, 25))

        self.script_content_layout.addWidget(self.script_recover_line_edit, 1, 1, 1, 1)

        self.script_backup_line_edit = QLineEdit(self.script_widget)
        self.script_backup_line_edit.setObjectName(u"script_backup_line_edit")
        self.script_backup_line_edit.setMinimumSize(QSize(0, 25))

        self.script_content_layout.addWidget(self.script_backup_line_edit, 0, 1, 1, 1)

        self.script_recover_label = QLabel(self.script_widget)
        self.script_recover_label.setObjectName(u"script_recover_label")
        self.script_recover_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.script_content_layout.addWidget(self.script_recover_label, 1, 0, 1, 1)

        self.script_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.script_content_layout.addItem(self.script_spacer, 2, 1, 1, 1)


        self.script_layout.addLayout(self.script_content_layout)

        self.script_layout.setStretch(2, 1)

        self.right_layout.addWidget(self.script_widget)

        self.folder_widget = QWidget(SourcePopupLayout)
        self.folder_widget.setObjectName(u"folder_widget")
        self.folder_layout = QVBoxLayout(self.folder_widget)
        self.folder_layout.setSpacing(5)
        self.folder_layout.setObjectName(u"folder_layout")
        self.folder_layout.setContentsMargins(10, 10, 10, 10)
        self.folder_title_layout = QHBoxLayout()
        self.folder_title_layout.setSpacing(5)
        self.folder_title_layout.setObjectName(u"folder_title_layout")
        self.folder_title_layout.setContentsMargins(5, 5, 5, 5)
        self.folder_title_label = QLabel(self.folder_widget)
        self.folder_title_label.setObjectName(u"folder_title_label")
        sizePolicy1.setHeightForWidth(self.folder_title_label.sizePolicy().hasHeightForWidth())
        self.folder_title_label.setSizePolicy(sizePolicy1)

        self.folder_title_layout.addWidget(self.folder_title_label)

        self.folder_radio_button = QRadioButton(self.folder_widget)
        self.folder_radio_button.setObjectName(u"folder_radio_button")

        self.folder_title_layout.addWidget(self.folder_radio_button)


        self.folder_layout.addLayout(self.folder_title_layout)

        self.folder_separator_line = QFrame(self.folder_widget)
        self.folder_separator_line.setObjectName(u"folder_separator_line")
        self.folder_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.folder_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.folder_layout.addWidget(self.folder_separator_line)

        self.folder_content_layout = QGridLayout()
        self.folder_content_layout.setSpacing(10)
        self.folder_content_layout.setObjectName(u"folder_content_layout")
        self.folder_path_label = QLabel(self.folder_widget)
        self.folder_path_label.setObjectName(u"folder_path_label")
        self.folder_path_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.folder_content_layout.addWidget(self.folder_path_label, 0, 0, 1, 1)

        self.folder_path_line_edit = QLineEdit(self.folder_widget)
        self.folder_path_line_edit.setObjectName(u"folder_path_line_edit")
        self.folder_path_line_edit.setMinimumSize(QSize(0, 25))

        self.folder_content_layout.addWidget(self.folder_path_line_edit, 0, 1, 1, 1)

        self.folder_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.folder_content_layout.addItem(self.folder_spacer, 1, 1, 1, 1)

        self.browse_button = QPushButton(self.folder_widget)
        self.browse_button.setObjectName(u"browse_button")
        sizePolicy2.setHeightForWidth(self.browse_button.sizePolicy().hasHeightForWidth())
        self.browse_button.setSizePolicy(sizePolicy2)
        self.browse_button.setMinimumSize(QSize(25, 25))
        self.browse_button.setMaximumSize(QSize(25, 25))
        self.browse_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.browse_button.setFocusPolicy(Qt.ClickFocus)

        self.folder_content_layout.addWidget(self.browse_button, 0, 2, 1, 1)


        self.folder_layout.addLayout(self.folder_content_layout)

        self.folder_layout.setStretch(2, 1)

        self.right_layout.addWidget(self.folder_widget)

        self.right_layout.setStretch(0, 1)
        self.right_layout.setStretch(1, 1)

        self.main_layout.addLayout(self.right_layout)

        self.main_layout.setStretch(0, 4)
        self.main_layout.setStretch(1, 5)

        self.source_popup_layout.addLayout(self.main_layout)

        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setSpacing(10)
        self.buttons_layout.setObjectName(u"buttons_layout")
        self.buttons_layout.setContentsMargins(-1, 0, -1, -1)
        self.buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)

        self.buttons_layout.addItem(self.buttons_spacer)

        self.back_button = QPushButton(SourcePopupLayout)
        self.back_button.setObjectName(u"back_button")
        self.back_button.setMinimumSize(QSize(0, 30))
        self.back_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.buttons_layout.addWidget(self.back_button)

        self.apply_button = QPushButton(SourcePopupLayout)
        self.apply_button.setObjectName(u"apply_button")
        self.apply_button.setMinimumSize(QSize(0, 30))
        self.apply_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.buttons_layout.addWidget(self.apply_button)

        self.buttons_layout.setStretch(0, 5)
        self.buttons_layout.setStretch(1, 1)
        self.buttons_layout.setStretch(2, 2)

        self.source_popup_layout.addLayout(self.buttons_layout)

        self.source_popup_layout.setStretch(1, 1)

        self.retranslateUi(SourcePopupLayout)

        QMetaObject.connectSlotsByName(SourcePopupLayout)
    # setupUi

    def retranslateUi(self, SourcePopupLayout):
        self.title_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u0418\u0441\u0442\u043e\u0447\u043d\u0438\u043a", None))
        self.database_title_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u0411\u0430\u0437\u0430 \u0434\u0430\u043d\u043d\u044b\u0445", None))
        self.database_radio_button.setText("")
        self.database_password_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u041f\u0430\u0440\u043e\u043b\u044c:", None))
        self.database_user_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u041f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044c:", None))
        self.database_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u0411\u0430\u0437\u0430 \u0434\u0430\u043d\u043d\u044b\u0445:", None))
        self.database_address_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u0410\u0434\u0440\u0435\u0441:", None))
        self.show_password_button.setText("")
        self.database_type_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u0411\u0430\u0437\u0430 \u0434\u0430\u043d\u043d\u044b\u0445:", None))
        self.script_title_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u0421\u043a\u0440\u0438\u043f\u0442", None))
        self.script_radio_button.setText("")
        self.script_backup_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u0421\u043a\u0440\u0438\u043f\u0442 \u043a\u043e\u043f\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.script_recover_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u0421\u043a\u0440\u0438\u043f\u0442 \u0432\u043e\u0441\u0441\u0442\u0430\u043d\u043e\u0432\u043b\u0435\u043d\u0438\u044f:", None))
        self.folder_title_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u0414\u0438\u0440\u0435\u043a\u0442\u043e\u0440\u0438\u044f", None))
        self.folder_radio_button.setText("")
        self.folder_path_label.setText(QCoreApplication.translate("SourcePopupLayout", u"\u041f\u0443\u0442\u044c:", None))
        self.browse_button.setText(QCoreApplication.translate("SourcePopupLayout", u"...", None))
        self.back_button.setText(QCoreApplication.translate("SourcePopupLayout", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.apply_button.setText(QCoreApplication.translate("SourcePopupLayout", u"\u041f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c", None))
        pass
    # retranslateUi

