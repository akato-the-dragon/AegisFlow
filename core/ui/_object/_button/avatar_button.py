""" Avatar button object module"""

# Import modules
from typing import Optional
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPainterPath, QColor, QBrush, QPen, QPixmap, QIcon
from PySide6.QtCore import Qt, QEvent, QRectF, QSizeF, QPropertyAnimation, QEasingCurve, Property

from core.style.gui import change_icon_color

# Import ui object modules
from core.ui.object.button.title_button import TitleButton


# Avatar button class
class AvatarButton(TitleButton):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        # Avatar properties
        self._avatar = QPixmap()

        # Background properties
        self._ov_color = QColor(0, 0, 0)

        self._ov_hover_from = 0
        self._ov_hover_to = 150

        self._ov_click_from = self._ov_hover_to
        self._ov_click_to = 200

        # Icon properties
        self._icon_fade_from = 0
        self._icon_fade_to = 255

        self._icon_fade_easing_curve = QEasingCurve.Type.OutCubic
        self._icon_fade_duration = 150

        self._icon_alpha = self._icon_fade_from

        # Init animation
        self._icon_fade_animation = QPropertyAnimation(self, b"icon_alpha")

        self.__init_animation_properties()
        self.leaveEvent(None)

    def __init_animation_properties(self) -> None:
        self._ov_animation.setEasingCurve(self._ov_easing_curve)
        self._ov_animation.setDuration(self._ov_duration)

        self._icon_animation.setEasingCurve(self._icon_easing_curve)
        self._icon_animation.setDuration(self._icon_duration)

        self._icon_fade_animation.setEasingCurve(self._icon_fade_easing_curve)
        self._icon_fade_animation.setDuration(self._icon_fade_duration)

        self._icon_fade_animation.setStartValue(self._icon_fade_from)
        self._icon_fade_animation.setEndValue(self._icon_fade_to)

    def paintEvent(self, event: QEvent) -> None:
        # Get painter object
        painter = QPainter(self)

        # Set painter render hints
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Draw avatar
        if isinstance(self._avatar, QPixmap):
            avatar_rect = QRectF(0, 0, self.width(), self.height())

            # Apply rounded clip path
            rounded_clip_path = QPainterPath()
            rounded_clip_path.addRoundedRect(avatar_rect, self._radius, self._radius)

            painter.setClipping(True)
            painter.setClipPath(rounded_clip_path)
            
            rescaled_pixmap = self._avatar.scaled(self.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            painter.drawPixmap(avatar_rect.toAlignedRect(), rescaled_pixmap)

            painter.setClipping(False)

        # Draw background
        if self._ov_color:
            background_rect = QRectF(0, 0, self.width(), self.height())
            
            self._ov_color.setAlpha(self._ov_alpha)

            # Apply rounded clip path
            rounded_clip_path = QPainterPath()
            rounded_clip_path.addRoundedRect(avatar_rect, self._radius - 1, self._radius - 1)

            painter.setClipping(True)
            painter.setClipPath(rounded_clip_path)

            painter.setBrush(QBrush(self._ov_color))
            painter.setPen(QPen(Qt.GlobalColor.transparent))

            painter.drawRect(background_rect)

            painter.setClipping(False)
        
        # Draw icon
        if self.icon() and self.iconSize():
            final_width = self.iconSize().width() * self._icon_scale
            final_height = self.iconSize().height() * self._icon_scale

            icon = change_icon_color(self.icon(), self._icon_color, self._icon_alpha, QSizeF(final_width, final_height))
            
            icon_rect = QRectF(
                (self.width() - final_width) / 2.0,
                (self.height() - final_height) / 2.0,
                final_width,
                final_height
            )

            icon.paint(
                painter,
                icon_rect.toAlignedRect(),
                Qt.AlignmentFlag.AlignCenter,
                QIcon.Mode.Normal,
                QIcon.State.Off
            )

    def enterEvent(self, event: QEvent) -> None:
        super().enterEvent(event)

        # Start icon fade animation
        self._icon_fade_animation.setDirection(QPropertyAnimation.Direction.Forward)
        self._icon_fade_animation.start()
    
    def leaveEvent(self, event: QEvent) -> None:
        super().leaveEvent(event)

        # Start icon fade animation
        self._icon_fade_animation.setDirection(QPropertyAnimation.Direction.Backward)
        self._icon_fade_animation.start()

    @Property(QPixmap)
    def avatar(self) -> QPixmap:
        return self._avatar
    
    @avatar.setter
    def avatar(self, value: QPixmap) -> None:
        self._avatar = value

    @Property(int)
    def icon_fade_from(self) -> int:
        return self._icon_fade_from
    
    @icon_fade_from.setter
    def icon_fade_from(self, value: int) -> None:
        self._icon_fade_from = value

    @Property(int)
    def icon_fade_to(self) -> int:
        return self._icon_fade_to
    
    @icon_fade_to.setter
    def icon_fade_to(self, value: int) -> None:
        self._icon_fade_to = value

    @Property(QEasingCurve)
    def icon_fade_easing_curve(self) -> QEasingCurve:
        return self._icon_fade_easing_curve
    
    @icon_fade_easing_curve.setter
    def icon_fade_easing_curve(self, value: QEasingCurve) -> None:
        self._icon_fade_easing_curve = value

    @Property(int)
    def icon_fade_duration(self) -> int:
        return self._icon_fade_duration
    
    @icon_fade_duration.setter
    def icon_fade_duration(self, value: int) -> None:
        self._icon_fade_duration = value

    @Property(int)
    def icon_alpha(self) -> int:
        return self._icon_alpha
    
    @icon_alpha.setter
    def icon_alpha(self, value: int) -> None:
        self._icon_alpha = value
