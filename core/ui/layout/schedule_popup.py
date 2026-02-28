# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'schedule_popup.ui'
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
    QHBoxLayout, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QTimeEdit, QVBoxLayout, QWidget)

class Ui_SchedulePopupLayout(object):
    def setupUi(self, SchedulePopupLayout):
        if not SchedulePopupLayout.objectName():
            SchedulePopupLayout.setObjectName(u"SchedulePopupLayout")
        SchedulePopupLayout.resize(700, 400)
        SchedulePopupLayout.setMinimumSize(QSize(700, 400))
        self.schedule_popup_layout = QVBoxLayout(SchedulePopupLayout)
        self.schedule_popup_layout.setSpacing(15)
        self.schedule_popup_layout.setObjectName(u"schedule_popup_layout")
        self.schedule_popup_layout.setContentsMargins(15, 15, 15, 15)
        self.title_layout = QVBoxLayout()
        self.title_layout.setSpacing(5)
        self.title_layout.setObjectName(u"title_layout")
        self.title_label = QLabel(SchedulePopupLayout)
        self.title_label.setObjectName(u"title_label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.title_label.sizePolicy().hasHeightForWidth())
        self.title_label.setSizePolicy(sizePolicy)

        self.title_layout.addWidget(self.title_label)

        self.line = QFrame(SchedulePopupLayout)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.title_layout.addWidget(self.line)


        self.schedule_popup_layout.addLayout(self.title_layout)

        self.schedule_widget = QWidget(SchedulePopupLayout)
        self.schedule_widget.setObjectName(u"schedule_widget")
        self.schedule_layout = QGridLayout(self.schedule_widget)
        self.schedule_layout.setSpacing(10)
        self.schedule_layout.setObjectName(u"schedule_layout")
        self.schedule_layout.setContentsMargins(15, 15, 0, 15)
        self.schedule_h_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.schedule_layout.addItem(self.schedule_h_spacer, 0, 2, 1, 1)

        self.schedule_peroid_combo_box = QComboBox(self.schedule_widget)
        self.schedule_peroid_combo_box.setObjectName(u"schedule_peroid_combo_box")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.schedule_peroid_combo_box.sizePolicy().hasHeightForWidth())
        self.schedule_peroid_combo_box.setSizePolicy(sizePolicy1)
        self.schedule_peroid_combo_box.setMinimumSize(QSize(0, 25))

        self.schedule_layout.addWidget(self.schedule_peroid_combo_box, 1, 1, 1, 1)

        self.schedule_v_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.schedule_layout.addItem(self.schedule_v_spacer, 4, 1, 1, 1)

        self.schedule_frequency_label = QLabel(self.schedule_widget)
        self.schedule_frequency_label.setObjectName(u"schedule_frequency_label")
        self.schedule_frequency_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.schedule_layout.addWidget(self.schedule_frequency_label, 2, 0, 1, 1)

        self.schedule_frequency_combo_box = QComboBox(self.schedule_widget)
        self.schedule_frequency_combo_box.setObjectName(u"schedule_frequency_combo_box")
        sizePolicy1.setHeightForWidth(self.schedule_frequency_combo_box.sizePolicy().hasHeightForWidth())
        self.schedule_frequency_combo_box.setSizePolicy(sizePolicy1)
        self.schedule_frequency_combo_box.setMinimumSize(QSize(0, 25))

        self.schedule_layout.addWidget(self.schedule_frequency_combo_box, 2, 1, 1, 1)

        self.schedule_period_label = QLabel(self.schedule_widget)
        self.schedule_period_label.setObjectName(u"schedule_period_label")
        self.schedule_period_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.schedule_layout.addWidget(self.schedule_period_label, 1, 0, 1, 1)

        self.schedule_time_label = QLabel(self.schedule_widget)
        self.schedule_time_label.setObjectName(u"schedule_time_label")
        self.schedule_time_label.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.schedule_layout.addWidget(self.schedule_time_label, 0, 0, 1, 1)

        self.schedule_time_edit = QTimeEdit(self.schedule_widget)
        self.schedule_time_edit.setObjectName(u"schedule_time_edit")
        sizePolicy1.setHeightForWidth(self.schedule_time_edit.sizePolicy().hasHeightForWidth())
        self.schedule_time_edit.setSizePolicy(sizePolicy1)
        self.schedule_time_edit.setMinimumSize(QSize(0, 25))

        self.schedule_layout.addWidget(self.schedule_time_edit, 0, 1, 1, 1)

        self.last_backup_label = QLabel(self.schedule_widget)
        self.last_backup_label.setObjectName(u"last_backup_label")

        self.schedule_layout.addWidget(self.last_backup_label, 3, 1, 1, 1)


        self.schedule_popup_layout.addWidget(self.schedule_widget)

        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setSpacing(10)
        self.buttons_layout.setObjectName(u"buttons_layout")
        self.buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttons_layout.addItem(self.buttons_spacer)

        self.back_button = QPushButton(SchedulePopupLayout)
        self.back_button.setObjectName(u"back_button")
        self.back_button.setMinimumSize(QSize(0, 30))

        self.buttons_layout.addWidget(self.back_button)

        self.apply_button = QPushButton(SchedulePopupLayout)
        self.apply_button.setObjectName(u"apply_button")
        self.apply_button.setMinimumSize(QSize(0, 30))

        self.buttons_layout.addWidget(self.apply_button)

        self.buttons_layout.setStretch(0, 5)
        self.buttons_layout.setStretch(1, 1)
        self.buttons_layout.setStretch(2, 2)

        self.schedule_popup_layout.addLayout(self.buttons_layout)

        self.schedule_popup_layout.setStretch(1, 1)

        self.retranslateUi(SchedulePopupLayout)

        QMetaObject.connectSlotsByName(SchedulePopupLayout)
    # setupUi

    def retranslateUi(self, SchedulePopupLayout):
        self.title_label.setText(QCoreApplication.translate("SchedulePopupLayout", u"\u0420\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435", None))
        self.schedule_frequency_label.setText(QCoreApplication.translate("SchedulePopupLayout", u"\u0427\u0430\u0441\u0442\u043e\u0442\u0430:", None))
        self.schedule_period_label.setText(QCoreApplication.translate("SchedulePopupLayout", u"\u041f\u0435\u0440\u0438\u043e\u0434\u0438\u0447\u043d\u043e\u0441\u0442\u044c:", None))
        self.schedule_time_label.setText(QCoreApplication.translate("SchedulePopupLayout", u"\u0412\u0440\u0435\u043c\u044f:", None))
        self.last_backup_label.setText(QCoreApplication.translate("SchedulePopupLayout", u"\u041f\u043e\u0441\u043b\u0435\u0434\u043d\u0435\u0435 \u0432\u044b\u043f\u043e\u043b\u043d\u0435\u043d\u0438\u0435: <backup_timestamp>", None))
        self.back_button.setText(QCoreApplication.translate("SchedulePopupLayout", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.apply_button.setText(QCoreApplication.translate("SchedulePopupLayout", u"\u041f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c", None))
        pass
    # retranslateUi

