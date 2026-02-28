# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'title_bar.ui'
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
    QLayout, QSizePolicy, QVBoxLayout, QWidget)

from core.ui.object.button.icon_button import IconButton
from core.ui.object.button.maximize_button import MaximizeButton

class Ui_TitleBarLayout(object):
    def setupUi(self, TitleBarLayout):
        if not TitleBarLayout.objectName():
            TitleBarLayout.setObjectName(u"TitleBarLayout")
        TitleBarLayout.resize(1000, 42)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(TitleBarLayout.sizePolicy().hasHeightForWidth())
        TitleBarLayout.setSizePolicy(sizePolicy)
        TitleBarLayout.setMinimumSize(QSize(0, 42))
        TitleBarLayout.setMaximumSize(QSize(16777215, 42))
        self.title_bar_layout = QHBoxLayout(TitleBarLayout)
        self.title_bar_layout.setSpacing(0)
        self.title_bar_layout.setObjectName(u"title_bar_layout")
        self.title_bar_layout.setContentsMargins(0, 0, 0, 0)
        self.main_widget = QWidget(TitleBarLayout)
        self.main_widget.setObjectName(u"main_widget")
        self.main_layout = QHBoxLayout(self.main_widget)
        self.main_layout.setSpacing(10)
        self.main_layout.setObjectName(u"main_layout")
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.title_layout = QHBoxLayout()
        self.title_layout.setSpacing(5)
        self.title_layout.setObjectName(u"title_layout")
        self.title_layout.setContentsMargins(2, -1, -1, -1)
        self.icon_label = QLabel(self.main_widget)
        self.icon_label.setObjectName(u"icon_label")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.icon_label.sizePolicy().hasHeightForWidth())
        self.icon_label.setSizePolicy(sizePolicy1)
        self.icon_label.setMinimumSize(QSize(38, 38))
        self.icon_label.setMaximumSize(QSize(38, 38))

        self.title_layout.addWidget(self.icon_label)

        self.title_content_layout = QVBoxLayout()
        self.title_content_layout.setSpacing(0)
        self.title_content_layout.setObjectName(u"title_content_layout")
        self.title_content_layout.setContentsMargins(-1, 2, -1, 2)
        self.name_label = QLabel(self.main_widget)
        self.name_label.setObjectName(u"name_label")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.name_label.sizePolicy().hasHeightForWidth())
        self.name_label.setSizePolicy(sizePolicy2)
        self.name_label.setMinimumSize(QSize(200, 0))

        self.title_content_layout.addWidget(self.name_label)

        self.version_label = QLabel(self.main_widget)
        self.version_label.setObjectName(u"version_label")
        self.version_label.setMinimumSize(QSize(200, 0))

        self.title_content_layout.addWidget(self.version_label)

        self.title_content_layout.setStretch(0, 2)
        self.title_content_layout.setStretch(1, 1)

        self.title_layout.addLayout(self.title_content_layout)


        self.main_layout.addLayout(self.title_layout)

        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setSpacing(5)
        self.buttons_layout.setObjectName(u"buttons_layout")
        self.buttons_layout.setContentsMargins(10, -1, 10, -1)
        self.settings_button = IconButton(self.main_widget)
        self.settings_button.setObjectName(u"settings_button")
        sizePolicy1.setHeightForWidth(self.settings_button.sizePolicy().hasHeightForWidth())
        self.settings_button.setSizePolicy(sizePolicy1)
        self.settings_button.setMinimumSize(QSize(32, 32))
        self.settings_button.setMaximumSize(QSize(32, 32))
        self.settings_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.settings_button.setFocusPolicy(Qt.ClickFocus)

        self.buttons_layout.addWidget(self.settings_button)

        self.help_button = IconButton(self.main_widget)
        self.help_button.setObjectName(u"help_button")
        sizePolicy1.setHeightForWidth(self.help_button.sizePolicy().hasHeightForWidth())
        self.help_button.setSizePolicy(sizePolicy1)
        self.help_button.setMinimumSize(QSize(32, 32))
        self.help_button.setMaximumSize(QSize(32, 32))
        self.help_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.help_button.setFocusPolicy(Qt.ClickFocus)

        self.buttons_layout.addWidget(self.help_button)


        self.main_layout.addLayout(self.buttons_layout)

        self.separator_line = QFrame(self.main_widget)
        self.separator_line.setObjectName(u"separator_line")
        sizePolicy1.setHeightForWidth(self.separator_line.sizePolicy().hasHeightForWidth())
        self.separator_line.setSizePolicy(sizePolicy1)
        self.separator_line.setMinimumSize(QSize(0, 30))
        self.separator_line.setFrameShadow(QFrame.Plain)
        self.separator_line.setFrameShape(QFrame.Shape.VLine)

        self.main_layout.addWidget(self.separator_line)

        self.control_layout = QHBoxLayout()
        self.control_layout.setSpacing(0)
        self.control_layout.setObjectName(u"control_layout")
        self.control_layout.setSizeConstraint(QLayout.SetFixedSize)
        self.minimize_button = IconButton(self.main_widget)
        self.minimize_button.setObjectName(u"minimize_button")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.minimize_button.sizePolicy().hasHeightForWidth())
        self.minimize_button.setSizePolicy(sizePolicy3)
        self.minimize_button.setMinimumSize(QSize(35, 0))
        self.minimize_button.setMaximumSize(QSize(35, 16777215))
        self.minimize_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.minimize_button.setFocusPolicy(Qt.NoFocus)

        self.control_layout.addWidget(self.minimize_button)

        self.maximize_button = MaximizeButton(self.main_widget)
        self.maximize_button.setObjectName(u"maximize_button")
        sizePolicy3.setHeightForWidth(self.maximize_button.sizePolicy().hasHeightForWidth())
        self.maximize_button.setSizePolicy(sizePolicy3)
        self.maximize_button.setMinimumSize(QSize(35, 0))
        self.maximize_button.setMaximumSize(QSize(35, 16777215))
        self.maximize_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.maximize_button.setFocusPolicy(Qt.NoFocus)

        self.control_layout.addWidget(self.maximize_button)

        self.close_button = IconButton(self.main_widget)
        self.close_button.setObjectName(u"close_button")
        sizePolicy3.setHeightForWidth(self.close_button.sizePolicy().hasHeightForWidth())
        self.close_button.setSizePolicy(sizePolicy3)
        self.close_button.setMinimumSize(QSize(35, 0))
        self.close_button.setMaximumSize(QSize(35, 16777215))
        self.close_button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.close_button.setFocusPolicy(Qt.NoFocus)

        self.control_layout.addWidget(self.close_button)


        self.main_layout.addLayout(self.control_layout)


        self.title_bar_layout.addWidget(self.main_widget)


        self.retranslateUi(TitleBarLayout)

        QMetaObject.connectSlotsByName(TitleBarLayout)
    # setupUi

    def retranslateUi(self, TitleBarLayout):
        self.icon_label.setText("")
        self.name_label.setText(QCoreApplication.translate("TitleBarLayout", u"<app_name>", None))
        self.version_label.setText(QCoreApplication.translate("TitleBarLayout", u"<app_version>", None))
#if QT_CONFIG(tooltip)
        self.settings_button.setToolTip(QCoreApplication.translate("TitleBarLayout", u"\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438", None))
#endif // QT_CONFIG(tooltip)
        self.settings_button.setText("")
#if QT_CONFIG(tooltip)
        self.help_button.setToolTip(QCoreApplication.translate("TitleBarLayout", u"\u0421\u043f\u0440\u0430\u0432\u043a\u0430", None))
#endif // QT_CONFIG(tooltip)
        self.help_button.setText("")
#if QT_CONFIG(tooltip)
        self.minimize_button.setToolTip(QCoreApplication.translate("TitleBarLayout", u"\u0421\u0432\u0435\u0440\u043d\u0443\u0442\u044c", None))
#endif // QT_CONFIG(tooltip)
        self.minimize_button.setText("")
#if QT_CONFIG(tooltip)
        self.maximize_button.setToolTip(QCoreApplication.translate("TitleBarLayout", u"\u0420\u0430\u0437\u0432\u0435\u0440\u043d\u0443\u0442\u044c", None))
#endif // QT_CONFIG(tooltip)
        self.maximize_button.setText("")
#if QT_CONFIG(tooltip)
        self.close_button.setToolTip(QCoreApplication.translate("TitleBarLayout", u"\u0417\u0430\u043a\u0440\u044b\u0442\u044c", None))
#endif // QT_CONFIG(tooltip)
        self.close_button.setText("")
        pass
    # retranslateUi

