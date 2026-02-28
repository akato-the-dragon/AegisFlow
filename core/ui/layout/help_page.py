# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'help_page.ui'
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
    QListWidget, QListWidgetItem, QSizePolicy, QTextBrowser,
    QVBoxLayout, QWidget)

class Ui_HelpPageLayout(object):
    def setupUi(self, HelpPageLayout):
        if not HelpPageLayout.objectName():
            HelpPageLayout.setObjectName(u"HelpPageLayout")
        HelpPageLayout.resize(1000, 600)
        self.helkp_page_layout = QVBoxLayout(HelpPageLayout)
        self.helkp_page_layout.setSpacing(15)
        self.helkp_page_layout.setObjectName(u"helkp_page_layout")
        self.helkp_page_layout.setContentsMargins(15, 15, 15, 15)
        self.title_layout = QVBoxLayout()
        self.title_layout.setSpacing(5)
        self.title_layout.setObjectName(u"title_layout")
        self.title_label = QLabel(HelpPageLayout)
        self.title_label.setObjectName(u"title_label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.title_label.sizePolicy().hasHeightForWidth())
        self.title_label.setSizePolicy(sizePolicy)

        self.title_layout.addWidget(self.title_label)

        self.separator_line = QFrame(HelpPageLayout)
        self.separator_line.setObjectName(u"separator_line")
        self.separator_line.setFrameShape(QFrame.Shape.HLine)
        self.separator_line.setFrameShadow(QFrame.Shadow.Sunken)

        self.title_layout.addWidget(self.separator_line)


        self.helkp_page_layout.addLayout(self.title_layout)

        self.main_layout = QHBoxLayout()
        self.main_layout.setSpacing(10)
        self.main_layout.setObjectName(u"main_layout")
        self.list_widget = QListWidget(HelpPageLayout)
        self.list_widget.setObjectName(u"list_widget")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.list_widget.sizePolicy().hasHeightForWidth())
        self.list_widget.setSizePolicy(sizePolicy1)
        self.list_widget.setMinimumSize(QSize(200, 0))
        self.list_widget.setFrameShape(QFrame.NoFrame)
        self.list_widget.setFrameShadow(QFrame.Plain)

        self.main_layout.addWidget(self.list_widget)

        self.text_browser = QTextBrowser(HelpPageLayout)
        self.text_browser.setObjectName(u"text_browser")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.text_browser.sizePolicy().hasHeightForWidth())
        self.text_browser.setSizePolicy(sizePolicy2)
        self.text_browser.setFrameShape(QFrame.NoFrame)
        self.text_browser.setFrameShadow(QFrame.Plain)

        self.main_layout.addWidget(self.text_browser)


        self.helkp_page_layout.addLayout(self.main_layout)

        self.helkp_page_layout.setStretch(1, 1)

        self.retranslateUi(HelpPageLayout)

        QMetaObject.connectSlotsByName(HelpPageLayout)
    # setupUi

    def retranslateUi(self, HelpPageLayout):
        self.title_label.setText(QCoreApplication.translate("HelpPageLayout", u"\u0421\u043f\u0440\u0430\u0432\u043a\u0430 - <current_page>", None))
        pass
    # retranslateUi

