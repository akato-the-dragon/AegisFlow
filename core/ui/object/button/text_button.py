from typing import Optional
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QMouseEvent, QPainter, QColor, QBrush, QPen
from PySide6.QtCore import Qt, QEvent, Property, QParallelAnimationGroup, QEasingCurve

from core.ui.object.button.icon_button import IconButton


class TextButton(IconButton):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        # Text properties
        self._text_color = QColor(255, 255, 255)
    
    def paintEvent(self, event: QEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Draw background
        bg_rect = self.rect()

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(self._bg_color))

        painter.drawRoundedRect(bg_rect, self._radius, self._radius)

        # Draw overlay
        ov_rect = self.rect()

        self._ov_color.setAlpha(self._ov_alpha)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(self._ov_color))

        painter.drawRoundedRect(ov_rect, self._radius, self._radius)

        # Draw icon
        if self.text():
            text_rect = self.rect()

            painter.setPen(QPen(self._text_color))
            painter.setBrush(Qt.BrushStyle.NoBrush)

            painter.drawText(text_rect, Qt.AlignmentFlag.AlignCenter, self.text())

    def enterEvent(self, event: QEvent) -> None:
        super().enterEvent(event)

        # Set overlay values
        self._ov_animation.setStartValue(self._ov_hover_from)
        self._ov_animation.setEndValue(self._ov_hover_to)

        # Set icon values
        self._icon_animation.setStartValue(self._icon_hover_from)
        self._icon_animation.setEndValue(self._icon_hover_to)

        # Start animation
        self._button_animation_group.setDirection(QParallelAnimationGroup.Direction.Forward)
        self._button_animation_group.start()
    
    def leaveEvent(self, event: QEvent) -> None:
        super().leaveEvent(event)

        # Set overlay values
        self._ov_animation.setStartValue(self._ov_hover_from)
        self._ov_animation.setEndValue(self._ov_hover_to)

        # Set icon values
        self._icon_animation.setStartValue(self._icon_hover_from)
        self._icon_animation.setEndValue(self._icon_hover_to)

        # Start animation
        self._button_animation_group.setDirection(QParallelAnimationGroup.Direction.Backward)
        self._button_animation_group.start()

    def mousePressEvent(self, event: QMouseEvent) -> None:
        super().mousePressEvent(event)

        if event.button() == Qt.MouseButton.LeftButton:
            # Set overlay values
            self._ov_animation.setStartValue(self._ov_click_from)
            self._ov_animation.setEndValue(self._ov_click_to)

            # Set icon values
            self._icon_animation.setStartValue(self._icon_click_from)
            self._icon_animation.setEndValue(self._icon_click_to)

            # Start animation
            self._button_animation_group.setDirection(QParallelAnimationGroup.Direction.Forward)
            self._button_animation_group.start()
        
    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        super().mouseReleaseEvent(event)

        if event.button() == Qt.MouseButton.LeftButton:
            # Set overlay values
            self._ov_animation.setStartValue(self._ov_click_from)
            self._ov_animation.setEndValue(self._ov_click_to)

            # Set icon values
            self._icon_animation.setStartValue(self._icon_click_from)
            self._icon_animation.setEndValue(self._icon_click_to)

            # Start animation
            self._button_animation_group.setDirection(QParallelAnimationGroup.Direction.Backward)
            self._button_animation_group.start()

    @Property(QColor)
    def text_color(self) -> QColor:
        return self._text_color
    
    @text_color.setter
    def text_color(self, value: QColor) -> None:
        self._text_color = value
        self.update()
