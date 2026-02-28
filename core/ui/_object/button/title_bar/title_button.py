""" Core title button module. Not for use! """

# Import modules
from typing import Optional
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QBrush, QPen, QColor, QIcon
from PySide6.QtCore import Qt, QEvent, QRect, QSize, Property, QPropertyAnimation, QEasingCurve

# Import core modules
from core.style.gui import change_icon_color

from core.ui.object.button.title_bar.core_title_button import CoreTitleButton


# Title button class
class TitleButton(CoreTitleButton):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        # Global properties
        self._radius = 0

        self._padding = 5
        self._gap = 5

        # Background properties
        self._bg_color = QColor(0, 0, 0, 0)

        # Overlay properties
        self._ov_color = QColor(255, 255, 255, 0)

        self._ov_alpha = 0

        self._ov_hover_from = self._ov_alpha
        self._ov_hover_to = 100

        self._ov_click_from = self._ov_hover_to
        self._ov_click_to = 150

        self._ov_easing_curve = QEasingCurve.Type.OutCubic
        self._ov_duration = 200

        # Icon properties
        self._icon_color = QColor(255, 255, 255)

        self._icon_scale = 1.0

        self._icon_hover_from = self._icon_scale
        self._icon_hover_to = 1.5

        self._icon_click_from = self._icon_hover_to
        self._icon_click_to = 2.0

        self._icon_easing_curve = QEasingCurve.Type.OutCubic
        self._icon_duration = 200

        # Text properties
        self._text_color = QColor(255, 255, 255)

        # Init animations
        self._ov_animation = QPropertyAnimation(self, b"ov_alpha")
        self._icon_animation = QPropertyAnimation(self, b"icon_scale")

        self._init_animation_properties()
    
    def _init_animation_properties(self) -> None:
        self._ov_animation.setEasingCurve(self._ov_easing_curve)
        self._ov_animation.setDuration(self._ov_duration)

        self._icon_animation.setEasingCurve(self._icon_easing_curve)
        self._icon_animation.setDuration(self._icon_duration)

    def paintEvent(self, event: QEvent) -> None:
        # Create painter class object
        painter = QPainter(self)

        # Set painter render hints
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Get rect
        rect = self.rect()

        # Draw background
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(self._bg_color))

        painter.drawRoundedRect(rect, self._radius, self._radius)

        # Draw overlay
        self._ov_color.setAlpha(self._ov_alpha)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(self._ov_color))

        painter.drawRoundedRect(rect, self._radius, self._radius)

        # Draw icon
        icon_size = QSize(self.iconSize().width() * self._icon_scale,
                          self.iconSize().height() * self._icon_scale)

        if self.text():
            icon_rect = QRect(self._padding + (icon_size.width() - self.iconSize().width()) / 2,
                              self._padding + (icon_size.height() - self.iconSize().height()) / 2, 
                              icon_size.width(),
                              icon_size.height())
        else:
            icon_rect = QRect((rect.width() - self._padding * 2 - icon_size.width()) / 2,
                              (rect.height() - self._padding * 2 - icon_size.height()) / 2, 
                              icon_size.width(),
                              icon_size.height())

        icon = change_icon_color(self.icon(), self._icon_color, base_size=icon_size)

        mode = QIcon.Mode.Disabled if not self.isEnabled() else QIcon.Mode.Normal
        state = QIcon.State.On if self.isChecked() else QIcon.State.Off

        icon.paint(painter, icon_rect, Qt.AlignmentFlag.AlignCenter, mode, state)

        # Draw text
        if self.icon().isNull():
            text_rect = QRect(self._padding, self._padding, 
                              rect.width() - self._padding,
                              rect.height() - self._padding)
            text_alignment = Qt.AlignmentFlag.AlignCenter
        else:
            text_rect = QRect(self._padding + self.iconSize().width() + self._gap,
                              self._padding, rect.width() - self._padding,
                              rect.height() - self._padding)
            text_alignment = Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft
        
        painter.setPen(QPen(self._text_color))
        painter.setBrush(Qt.BrushStyle.NoBrush)

        painter.drawText(text_rect, text_alignment, self.text())

    def enterEvent(self, event: QEvent) -> None:
        super().enterEvent(event)

        self._ov_animation.setStartValue(self._ov_hover_from)
        self._ov_animation.setEndValue(self._ov_hover_to)
        
        self._ov_animation.setDirection(QPropertyAnimation.Direction.Forward)
        self._ov_animation.start()

        self._icon_animation.setStartValue(self._icon_hover_from)
        self._icon_animation.setEndValue(self._icon_hover_to)
        
        self._icon_animation.setDirection(QPropertyAnimation.Direction.Forward)
        self._icon_animation.start()

    def leaveEvent(self, event: QEvent) -> None:
        super().leaveEvent(event)

        self._ov_animation.setStartValue(self._ov_hover_from)
        self._ov_animation.setEndValue(self._ov_hover_to)
        
        self._ov_animation.setDirection(QPropertyAnimation.Direction.Backward)
        self._ov_animation.start()

        self._icon_animation.setStartValue(self._icon_hover_from)
        self._icon_animation.setEndValue(self._icon_hover_to)
        
        self._icon_animation.setDirection(QPropertyAnimation.Direction.Backward)
        self._icon_animation.start()

    def mousePressEvent(self, event: QEvent) -> None:
        super().mousePressEvent(event)

        self._ov_animation.setStartValue(self._ov_click_from)
        self._ov_animation.setEndValue(self._ov_click_to)
        
        self._ov_animation.setDirection(QPropertyAnimation.Direction.Forward)
        self._ov_animation.start()

        self._icon_animation.setStartValue(self._icon_click_from)
        self._icon_animation.setEndValue(self._icon_click_to)
        
        self._icon_animation.setDirection(QPropertyAnimation.Direction.Forward)
        self._icon_animation.start()

    def mouseReleaseEvent(self, event: QEvent) -> None:
        super().mouseReleaseEvent(event)

        self._ov_animation.setStartValue(self._ov_click_from)
        self._ov_animation.setEndValue(self._ov_click_to)
        
        self._ov_animation.setDirection(QPropertyAnimation.Direction.Backward)
        self._ov_animation.start()

        self._icon_animation.setStartValue(self._icon_click_from)
        self._icon_animation.setEndValue(self._icon_click_to)
        
        self._icon_animation.setDirection(QPropertyAnimation.Direction.Backward)
        self._icon_animation.start()

    def sizeHint(self) -> QSize:
        width = self._padding * 2
        height = self._padding * 2

        if not self.icon().isNull():
            width += self.iconSize().width()
            icon_height = height + self.iconSize().height()
        
        if self.text():
            width += self.fontMetrics().horizontalAdvance(self.text())
            height_text = height + self.fontMetrics().height()
        
        if not self.icon().isNull() and self.text():
            width += self._gap
        
        height = max(icon_height, height_text)

        return QSize(width, height)

    @Property(int)
    def radius(self) -> int:
        return self._radius
    
    @radius.setter
    def radius(self, radius: int) -> None:
        self._radius = radius
        self.update()

    @Property(int)
    def padding(self) -> int:
        return self._padding
    
    @padding.setter
    def padding(self, padding: int) -> None:
        self._padding = padding
        self.update()

    @Property(int)
    def gap(self) -> int:
        return self._gap
    
    @gap.setter
    def gap(self, gap: int) -> None:
        self._gap = gap
        self.update()

    @Property(QColor)
    def bg_color(self) -> QColor:
        return self._bg_color
    
    @bg_color.setter
    def bg_color(self, color: QColor) -> None:
        self._bg_color = color
        self.update()

    @Property(QColor)
    def ov_color(self) -> QColor:
        return self._ov_color
    
    @ov_color.setter
    def ov_color(self, color: QColor) -> None:
        self._ov_color = color
        self.update()

    @Property(int)
    def ov_hover_from(self) -> int:
        return self._ov_hover_from
    
    @ov_hover_from.setter
    def ov_hover_from(self, value: int) -> None:
        self._ov_hover_from = value
        self.ov_alpha = value

    @Property(int)
    def ov_hover_to(self) -> int:
        return self._ov_hover_to
    
    @ov_hover_to.setter
    def ov_hover_to(self, value: int) -> None:
        self._ov_hover_to = value

    @Property(int)
    def ov_click_from(self) -> int:
        return self._ov_click_from
    
    @ov_click_from.setter
    def ov_click_from(self, value: int) -> None:
        self._ov_click_from = value
        self.ov_hover_to = value

    @Property(int)
    def ov_click_to(self) -> int:
        return self._ov_click_to
    
    @ov_click_to.setter
    def ov_click_to(self, value: int) -> None:
        self._ov_click_to = value

    @Property(QEasingCurve)
    def ov_easing_curve(self) -> QEasingCurve:
        return self._ov_easing_curve
    
    @ov_easing_curve.setter
    def ov_easing_curve(self, easing_curve: QEasingCurve) -> None:
        self._ov_easing_curve = easing_curve
        self._init_animation_properties()
    
    @Property(int)
    def ov_duration(self) -> int:
        return self._ov_duration
    
    @ov_duration.setter
    def ov_duration(self, duration: int) -> None:
        self._ov_duration = duration
        self._init_animation_properties()

    @Property(int)
    def ov_alpha(self) -> int:
        return self._ov_alpha
    
    @ov_alpha.setter
    def ov_alpha(self, alpha: int) -> None:
        self._ov_alpha = alpha
        self.update()

    @Property(QColor)
    def icon_color(self) -> QColor:
        return self._icon_color
    
    @icon_color.setter
    def icon_color(self, color: QColor) -> None:
        self._icon_color = color
        self.update()

    @Property(float)
    def icon_hover_from(self) -> float:
        return self._icon_hover_from
    
    @icon_hover_from.setter
    def icon_hover_from(self, value: float) -> None:
        self._icon_hover_from = value
        self.icon_scale = value

    @Property(float)
    def icon_hover_to(self) -> float:
        return self._icon_hover_to
    
    @icon_hover_to.setter
    def icon_hover_to(self, value: float) -> None:
        self._icon_hover_to = value

    @Property(float)
    def icon_click_from(self) -> float:
        return self._icon_click_from
    
    @icon_click_from.setter
    def icon_click_from(self, value: float) -> None:
        self._icon_click_from = value
        self.icon_hover_to = value

    @Property(float)
    def icon_click_to(self) -> float:
        return self._icon_click_to
    
    @icon_click_to.setter
    def icon_click_to(self, value: float) -> None:
        self._icon_click_to = value

    @Property(QEasingCurve)
    def icon_easing_curve(self) -> QEasingCurve:
        return self._icon_easing_curve
    
    @icon_easing_curve.setter
    def icon_easing_curve(self, easing_curve: QEasingCurve) -> None:
        self._icon_easing_curve = easing_curve
        self._init_animation_properties()
    
    @Property(int)
    def icon_duration(self) -> int:
        return self._icon_duration
    
    @icon_duration.setter
    def icon_duration(self, duration: int) -> None:
        self._icon_duration = duration
        self._init_animation_properties()

    @Property(float)
    def icon_scale(self) -> float:
        return self._icon_scale
    
    @icon_scale.setter
    def icon_scale(self, scale: float) -> None:
        self._icon_scale = scale
        self.update()

    @Property(QColor)
    def text_color(self) -> QColor:
        return self._text_color
    
    @text_color.setter
    def text_color(self, color: QColor) -> None:
        self._text_color = color
        self.update()
