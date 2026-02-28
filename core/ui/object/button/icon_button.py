from typing import Optional
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QMouseEvent, QPainter, QColor, QBrush, QIcon
from PySide6.QtCore import Qt, QEvent, Property, QRectF, QSizeF, QPropertyAnimation, QParallelAnimationGroup, QEasingCurve

from core.style.gui import change_icon_color

from core.ui.object.button.core_button import CoreButton


class IconButton(CoreButton):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        # Global properties
        self._radius = 0

        # Background properties
        self._bg_color = QColor(0, 0, 0, 0)

        # Overlay properties
        self._ov_color = QColor(255, 255, 255)

        self._ov_alpha = 0

        self._ov_hover_from = self._ov_alpha
        self._ov_hover_to = 25

        self._ov_click_from = self._ov_hover_to
        self._ov_click_to = 50

        self._ov_easing_curve = QEasingCurve.Type.OutCubic
        self._ov_duration = 150

        # Icon properties
        self._icon_color = QColor(255, 255, 255)

        self._icon_scale = 1.0

        self._icon_hover_from = self._icon_scale
        self._icon_hover_to = 1.15
        
        self._icon_click_from = self._icon_hover_to
        self._icon_click_to = 1.25

        self._icon_easing_curve = QEasingCurve.Type.OutCubic
        self._icon_duration = 200

        # Init animation
        self._button_animation_group = QParallelAnimationGroup(self)

        self._ov_animation = QPropertyAnimation(self, b"ov_alpha")
        self._icon_animation = QPropertyAnimation(self, b"icon_scale")

        self._button_animation_group.addAnimation(self._ov_animation)
        self._button_animation_group.addAnimation(self._icon_animation)
    
    def _init_animation_properties(self) -> None:
        self._ov_animation.setEasingCurve(self._ov_easing_curve)
        self._ov_animation.setDuration(self._ov_duration)

        self._icon_animation.setEasingCurve(self._icon_easing_curve)
        self._icon_animation.setDuration(self._icon_duration)
    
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
        if not self.icon().isNull():
            icon_size = QSizeF(self.iconSize().width() * self._icon_scale,
                            self.iconSize().height() * self._icon_scale)
            
            icon_rect = QRectF((self.width() - icon_size.width()) / 2.0,
                            (self.height() - icon_size.height()) / 2.0,
                            icon_size.width(),
                            icon_size.height())
            
            icon = change_icon_color(self.icon(), self._icon_color, base_size=icon_size)

            icon.paint(
                    painter,
                    icon_rect.toAlignedRect(),
                    Qt.AlignmentFlag.AlignCenter,
                    QIcon.Mode.Normal,
                    QIcon.State.Off
                )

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

    @Property(int)
    def radius(self) -> int:
        return self._radius
    
    @radius.setter
    def radius(self, radius: int) -> None:
        self._radius = radius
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

    @Property(int)
    def ov_hover_to(self) -> int:
        return self._ov_hover_to
    
    @ov_hover_to.setter
    def ov_hover_to(self, value: int) -> None:
        self._ov_hover_to = value
        self._ov_click_from = self._ov_hover_to

    @Property(int)
    def ov_click_from(self) -> int:
        return self._ov_click_from
    
    @ov_click_from.setter
    def ov_click_from(self, value: int) -> None:
        self._ov_click_from = value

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

    @Property(int)
    def icon_hover_from(self) -> int:
        return self._icon_hover_from
    
    @icon_hover_from.setter
    def icon_hover_from(self, value: int) -> None:
        self._icon_hover_from = value
        self.icon_scale = value

    @Property(int)
    def icon_hover_to(self) -> int:
        return self._icon_hover_to
    
    @icon_hover_to.setter
    def icon_hover_to(self, value: int) -> None:
        self._icon_hover_to = value

    @Property(int)
    def icon_click_from(self) -> int:
        return self._icon_click_from
    
    @icon_click_from.setter
    def icon_click_from(self, value: int) -> None:
        self._icon_click_from = value
        self.icon_hover_to = value

    @Property(int)
    def icon_click_to(self) -> int:
        return self._icon_click_to
    
    @icon_click_to.setter
    def icon_click_to(self, value: int) -> None:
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
