# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'settings_page.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_SettingsPageLayout(object):
    def setupUi(self, SettingsPageLayout):
        if not SettingsPageLayout.objectName():
            SettingsPageLayout.setObjectName(u"SettingsPageLayout")
        SettingsPageLayout.resize(1000, 600)
        self.settings_page_layout = QVBoxLayout(SettingsPageLayout)
        self.settings_page_layout.setSpacing(15)
        self.settings_page_layout.setObjectName(u"settings_page_layout")
        self.settings_page_layout.setContentsMargins(15, 15, 15, 15)
        self.title_layout = QVBoxLayout()
        self.title_layout.setSpacing(5)
        self.title_layout.setObjectName(u"title_layout")
        self.title_label = QLabel(SettingsPageLayout)
        self.title_label.setObjectName(u"title_label")

        self.title_layout.addWidget(self.title_label)

        self.separator_line = QFrame(SettingsPageLayout)
        self.separator_line.setObjectName(u"separator_line")
        self.separator_line.setFrameShape(QFrame.Shape.HLine)
        self.separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.title_layout.addWidget(self.separator_line)


        self.settings_page_layout.addLayout(self.title_layout)

        self.scroll_area = QScrollArea(SettingsPageLayout)
        self.scroll_area.setObjectName(u"scroll_area")
        self.scroll_area.setMinimumSize(QSize(0, 25))
        self.scroll_area.setFrameShape(QFrame.NoFrame)
        self.scroll_area.setFrameShadow(QFrame.Plain)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area_content = QWidget()
        self.scroll_area_content.setObjectName(u"scroll_area_content")
        self.scroll_area_content.setGeometry(QRect(0, 0, 970, 480))
        self.scroll_area_layout = QVBoxLayout(self.scroll_area_content)
        self.scroll_area_layout.setSpacing(45)
        self.scroll_area_layout.setObjectName(u"scroll_area_layout")
        self.scroll_area_layout.setContentsMargins(10, 10, 10, 10)
        self.general_layout = QVBoxLayout()
        self.general_layout.setSpacing(10)
        self.general_layout.setObjectName(u"general_layout")
        self.general_title_layout = QVBoxLayout()
        self.general_title_layout.setSpacing(5)
        self.general_title_layout.setObjectName(u"general_title_layout")
        self.general_title_label = QLabel(self.scroll_area_content)
        self.general_title_label.setObjectName(u"general_title_label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.general_title_label.sizePolicy().hasHeightForWidth())
        self.general_title_label.setSizePolicy(sizePolicy)

        self.general_title_layout.addWidget(self.general_title_label)

        self.general_separator_line = QFrame(self.scroll_area_content)
        self.general_separator_line.setObjectName(u"general_separator_line")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.general_separator_line.sizePolicy().hasHeightForWidth())
        self.general_separator_line.setSizePolicy(sizePolicy1)
        self.general_separator_line.setMinimumSize(QSize(200, 0))
        self.general_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.general_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.general_title_layout.addWidget(self.general_separator_line)


        self.general_layout.addLayout(self.general_title_layout)

        self.general_content_layout = QGridLayout()
        self.general_content_layout.setSpacing(10)
        self.general_content_layout.setObjectName(u"general_content_layout")
        self.general_autorun_label = QLabel(self.scroll_area_content)
        self.general_autorun_label.setObjectName(u"general_autorun_label")
        self.general_autorun_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.general_content_layout.addWidget(self.general_autorun_label, 0, 0, 1, 1)

        self.general_autorun_check_box = QCheckBox(self.scroll_area_content)
        self.general_autorun_check_box.setObjectName(u"general_autorun_check_box")
        sizePolicy1.setHeightForWidth(self.general_autorun_check_box.sizePolicy().hasHeightForWidth())
        self.general_autorun_check_box.setSizePolicy(sizePolicy1)
        self.general_autorun_check_box.setMinimumSize(QSize(25, 25))

        self.general_content_layout.addWidget(self.general_autorun_check_box, 0, 1, 1, 1)

        self.general_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.general_content_layout.addItem(self.general_spacer, 0, 2, 1, 1)


        self.general_layout.addLayout(self.general_content_layout)

        self.general_layout.setStretch(1, 1)

        self.scroll_area_layout.addLayout(self.general_layout)

        self.source_layout = QVBoxLayout()
        self.source_layout.setSpacing(10)
        self.source_layout.setObjectName(u"source_layout")
        self.source_title_layout = QVBoxLayout()
        self.source_title_layout.setSpacing(5)
        self.source_title_layout.setObjectName(u"source_title_layout")
        self.source_title_label = QLabel(self.scroll_area_content)
        self.source_title_label.setObjectName(u"source_title_label")
        sizePolicy.setHeightForWidth(self.source_title_label.sizePolicy().hasHeightForWidth())
        self.source_title_label.setSizePolicy(sizePolicy)

        self.source_title_layout.addWidget(self.source_title_label)

        self.source_separator_line = QFrame(self.scroll_area_content)
        self.source_separator_line.setObjectName(u"source_separator_line")
        sizePolicy1.setHeightForWidth(self.source_separator_line.sizePolicy().hasHeightForWidth())
        self.source_separator_line.setSizePolicy(sizePolicy1)
        self.source_separator_line.setMinimumSize(QSize(200, 0))
        self.source_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.source_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.source_title_layout.addWidget(self.source_separator_line)


        self.source_layout.addLayout(self.source_title_layout)

        self.source_content_layout = QGridLayout()
        self.source_content_layout.setSpacing(10)
        self.source_content_layout.setObjectName(u"source_content_layout")
        self.source_go_to_button = QPushButton(self.scroll_area_content)
        self.source_go_to_button.setObjectName(u"source_go_to_button")
        self.source_go_to_button.setMinimumSize(QSize(0, 25))
        self.source_go_to_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.source_content_layout.addWidget(self.source_go_to_button, 0, 0, 1, 1)

        self.source_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.source_content_layout.addItem(self.source_spacer, 0, 1, 1, 1)


        self.source_layout.addLayout(self.source_content_layout)

        self.source_layout.setStretch(1, 1)

        self.scroll_area_layout.addLayout(self.source_layout)

        self.schedule_layout = QVBoxLayout()
        self.schedule_layout.setSpacing(10)
        self.schedule_layout.setObjectName(u"schedule_layout")
        self.schedule_title_layout = QVBoxLayout()
        self.schedule_title_layout.setSpacing(5)
        self.schedule_title_layout.setObjectName(u"schedule_title_layout")
        self.schedule_title_label = QLabel(self.scroll_area_content)
        self.schedule_title_label.setObjectName(u"schedule_title_label")
        sizePolicy.setHeightForWidth(self.schedule_title_label.sizePolicy().hasHeightForWidth())
        self.schedule_title_label.setSizePolicy(sizePolicy)

        self.schedule_title_layout.addWidget(self.schedule_title_label)

        self.schedule_separator_line = QFrame(self.scroll_area_content)
        self.schedule_separator_line.setObjectName(u"schedule_separator_line")
        sizePolicy1.setHeightForWidth(self.schedule_separator_line.sizePolicy().hasHeightForWidth())
        self.schedule_separator_line.setSizePolicy(sizePolicy1)
        self.schedule_separator_line.setMinimumSize(QSize(200, 0))
        self.schedule_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.schedule_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.schedule_title_layout.addWidget(self.schedule_separator_line)


        self.schedule_layout.addLayout(self.schedule_title_layout)

        self.schedule_content_layout = QGridLayout()
        self.schedule_content_layout.setSpacing(10)
        self.schedule_content_layout.setObjectName(u"schedule_content_layout")
        self.schedule_go_to_button = QPushButton(self.scroll_area_content)
        self.schedule_go_to_button.setObjectName(u"schedule_go_to_button")
        self.schedule_go_to_button.setMinimumSize(QSize(0, 25))
        self.schedule_go_to_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.schedule_content_layout.addWidget(self.schedule_go_to_button, 0, 0, 1, 1)

        self.schedule_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.schedule_content_layout.addItem(self.schedule_spacer, 0, 1, 1, 1)


        self.schedule_layout.addLayout(self.schedule_content_layout)

        self.schedule_layout.setStretch(1, 1)

        self.scroll_area_layout.addLayout(self.schedule_layout)

        self.cleaner_layout = QVBoxLayout()
        self.cleaner_layout.setSpacing(10)
        self.cleaner_layout.setObjectName(u"cleaner_layout")
        self.cleaner_title_layout = QVBoxLayout()
        self.cleaner_title_layout.setSpacing(5)
        self.cleaner_title_layout.setObjectName(u"cleaner_title_layout")
        self.cleaner_title_label = QLabel(self.scroll_area_content)
        self.cleaner_title_label.setObjectName(u"cleaner_title_label")
        sizePolicy.setHeightForWidth(self.cleaner_title_label.sizePolicy().hasHeightForWidth())
        self.cleaner_title_label.setSizePolicy(sizePolicy)

        self.cleaner_title_layout.addWidget(self.cleaner_title_label)

        self.cleaner_separator_line = QFrame(self.scroll_area_content)
        self.cleaner_separator_line.setObjectName(u"cleaner_separator_line")
        sizePolicy1.setHeightForWidth(self.cleaner_separator_line.sizePolicy().hasHeightForWidth())
        self.cleaner_separator_line.setSizePolicy(sizePolicy1)
        self.cleaner_separator_line.setMinimumSize(QSize(200, 0))
        self.cleaner_separator_line.setFrameShape(QFrame.Shape.HLine)
        self.cleaner_separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.cleaner_title_layout.addWidget(self.cleaner_separator_line)


        self.cleaner_layout.addLayout(self.cleaner_title_layout)

        self.cleaner_content_layout = QGridLayout()
        self.cleaner_content_layout.setSpacing(10)
        self.cleaner_content_layout.setObjectName(u"cleaner_content_layout")
        self.cleaner_clean_each_combo_box = QComboBox(self.scroll_area_content)
        self.cleaner_clean_each_combo_box.setObjectName(u"cleaner_clean_each_combo_box")
        self.cleaner_clean_each_combo_box.setMinimumSize(QSize(0, 25))

        self.cleaner_content_layout.addWidget(self.cleaner_clean_each_combo_box, 1, 1, 1, 1)

        self.cleaner_clean_each_label = QLabel(self.scroll_area_content)
        self.cleaner_clean_each_label.setObjectName(u"cleaner_clean_each_label")
        self.cleaner_clean_each_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.cleaner_content_layout.addWidget(self.cleaner_clean_each_label, 1, 0, 1, 1)

        self.cleaner_clean_old_label = QLabel(self.scroll_area_content)
        self.cleaner_clean_old_label.setObjectName(u"cleaner_clean_old_label")
        self.cleaner_clean_old_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.cleaner_content_layout.addWidget(self.cleaner_clean_old_label, 0, 0, 1, 1)

        self.cleaner_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.cleaner_content_layout.addItem(self.cleaner_spacer, 0, 2, 1, 1)

        self.cleaner_clean_old_check_box = QCheckBox(self.scroll_area_content)
        self.cleaner_clean_old_check_box.setObjectName(u"cleaner_clean_old_check_box")
        sizePolicy1.setHeightForWidth(self.cleaner_clean_old_check_box.sizePolicy().hasHeightForWidth())
        self.cleaner_clean_old_check_box.setSizePolicy(sizePolicy1)
        self.cleaner_clean_old_check_box.setMinimumSize(QSize(25, 25))

        self.cleaner_content_layout.addWidget(self.cleaner_clean_old_check_box, 0, 1, 1, 1)

        self.cleaner_last_clean_label = QLabel(self.scroll_area_content)
        self.cleaner_last_clean_label.setObjectName(u"cleaner_last_clean_label")
        sizePolicy.setHeightForWidth(self.cleaner_last_clean_label.sizePolicy().hasHeightForWidth())
        self.cleaner_last_clean_label.setSizePolicy(sizePolicy)

        self.cleaner_content_layout.addWidget(self.cleaner_last_clean_label, 2, 1, 1, 1)


        self.cleaner_layout.addLayout(self.cleaner_content_layout)

        self.scroll_content_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.cleaner_layout.addItem(self.scroll_content_spacer)

        self.cleaner_layout.setStretch(1, 1)

        self.scroll_area_layout.addLayout(self.cleaner_layout)

        self.scroll_area.setWidget(self.scroll_area_content)

        self.settings_page_layout.addWidget(self.scroll_area)

        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setSpacing(10)
        self.buttons_layout.setObjectName(u"buttons_layout")
        self.buttons_layout.setContentsMargins(-1, 0, -1, -1)
        self.buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)

        self.buttons_layout.addItem(self.buttons_spacer)

        self.back_button = QPushButton(SettingsPageLayout)
        self.back_button.setObjectName(u"back_button")
        self.back_button.setMinimumSize(QSize(0, 35))
        self.back_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.buttons_layout.addWidget(self.back_button)

        self.apply_button = QPushButton(SettingsPageLayout)
        self.apply_button.setObjectName(u"apply_button")
        self.apply_button.setMinimumSize(QSize(0, 35))
        self.apply_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.buttons_layout.addWidget(self.apply_button)

        self.buttons_layout.setStretch(0, 6)
        self.buttons_layout.setStretch(1, 1)
        self.buttons_layout.setStretch(2, 2)

        self.settings_page_layout.addLayout(self.buttons_layout)


        self.retranslateUi(SettingsPageLayout)

        QMetaObject.connectSlotsByName(SettingsPageLayout)
    # setupUi

    def retranslateUi(self, SettingsPageLayout):
        self.title_label.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438", None))
        self.general_title_label.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041e\u0441\u043d\u043e\u0432\u043d\u044b\u0435", None))
        self.general_autorun_label.setText(QCoreApplication.translate("SettingsPageLayout", u"\u0417\u0430\u043f\u0443\u0441\u043a\u0430\u0442\u044c \u0432\u043c\u0435\u0441\u0442\u0435 \u0441 \u0441\u0438\u0441\u0442\u0435\u043c\u043e\u0439:", None))
        self.general_autorun_check_box.setText("")
        self.source_title_label.setText(QCoreApplication.translate("SettingsPageLayout", u"\u0418\u0441\u0442\u043e\u0447\u043d\u0438\u043a", None))
        self.source_go_to_button.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041f\u0435\u0440\u0435\u0439\u0442\u0438...", None))
        self.schedule_title_label.setText(QCoreApplication.translate("SettingsPageLayout", u"\u0420\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.schedule_go_to_button.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041f\u0435\u0440\u0435\u0439\u0442\u0438...", None))
        self.cleaner_title_label.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041e\u0447\u0438\u0441\u0442\u043a\u0430", None))
        self.cleaner_clean_each_label.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041e\u0447\u0438\u0449\u0430\u0442\u044c \u043a\u0430\u0436\u0434\u044b\u0435:", None))
        self.cleaner_clean_old_label.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041e\u0447\u0438\u0449\u0430\u0442\u044c \u0441\u0442\u0430\u0440\u044b\u0435 \u0431\u0435\u043a\u0430\u043f\u044b:", None))
        self.cleaner_clean_old_check_box.setText("")
        self.cleaner_last_clean_label.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041f\u043e\u0441\u043b\u0435\u0434\u043d\u044f\u044f \u043e\u0447\u0438\u0441\u0442\u043a\u0430: <clear timestamp>", None))
        self.back_button.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.apply_button.setText(QCoreApplication.translate("SettingsPageLayout", u"\u041f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c", None))
        pass
    # retranslateUi

