""" Home button object module"""

# Import modules
from typing import Optional
from PySide6.QtCore import Qt, QEvent, QRectF, QSizeF, QVariantAnimation, QEasingCurve, Property
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QBrush, QPen, QIcon

# Import ui object modules
from core.ui.object.button.title_button import TitleButton


# Home button class
class HomeButton(TitleButton):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
    
    def paintEvent(self, event: QEvent) -> None:
        painter = QPainter(self)

        # Set painter render hints
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Draw background
        if self._ov_color:
            background_rect = QRectF(0, 0, self.width(), self.height())
            
            self._ov_color.setAlpha(self._ov_alpha)

            painter.setBrush(QBrush(self._ov_color))
            painter.setPen(QPen(Qt.GlobalColor.transparent))

            if self._radius == 0:
                painter.drawRect(background_rect.toAlignedRect())
            else:
                painter.drawRoundedRect(background_rect.toAlignedRect(), self._radius, self._radius)
        
        # Draw icon
        if self.icon() and self.iconSize():
            final_width = self.iconSize().width() * self._icon_scale
            final_height = self.iconSize().height() * self._icon_scale
            
            icon_rect = QRectF(
                (self.width() - final_width) / 2.0,
                (self.height() - final_height) / 2.0,
                final_width,
                final_height
            )

            self.icon().paint(
                painter,
                icon_rect.toAlignedRect(),
                Qt.AlignmentFlag.AlignCenter,
                QIcon.Mode.Normal,
                QIcon.State.Off
            )
        
        # Draw text
        if self.text() != "":
            text_rect = QRectF(0, 0, self.width(), self.height())

            painter.setBrush(QBrush(Qt.GlobalColor.transparent))
            painter.setPen(QPen(self._text_color))
            painter.setFont(self.font())

            painter.drawText(text_rect.toAlignedRect(), Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap, self.text())
