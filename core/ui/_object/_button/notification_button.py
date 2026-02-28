""" Notification button object module"""

# Import modules
from typing import Optional
from PySide6.QtCore import Qt, QEvent, Signal, QRectF, QSizeF, QVariantAnimation, QEasingCurve, Property
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPainterPath, QColor, QBrush, QPen, QIcon

# Import ui object modules
from core.ui.object.button.title_button import TitleButton


# Notification button class
class NotificationButton(TitleButton):
    value_changed = Signal(int)

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)

        self._notif_ov_color = QColor(255, 0, 0)
        self._notif_text_color = QColor(255, 255, 255)

        self._notif_gap = 2

        self._notif_from = 100
        self._notif_to = 150

        self._notif_easing_curve = QEasingCurve.Type.InOutCubic
        self._notif_duration = 250

        self._value = 0

        self._notif_animation = QVariantAnimation(self)
        self._notif_animation.valueChanged.connect(self.update)
        self._notif_animation.finished.connect(self.__animation_handler)

        self.__init_animation_properties()
    
    def __init_animation_properties(self) -> None:
        self._notif_animation.setStartValue(self._notif_from)
        self._notif_animation.setEndValue(self._notif_to)
        self._notif_animation.setEasingCurve(self._notif_easing_curve)
        self._notif_animation.setDuration(self._notif_duration)
    
    def __get_short_value(self) -> None:
        return str(self._value) if self._value < 9 else "9+"

    def __animation_handler(self) -> None:
        if self._notif_animation.direction() == QVariantAnimation.Direction.Forward:
            self._notif_animation.setDirection(QVariantAnimation.Direction.Backward)
            self._notif_animation.start()
        else:
            self._notif_animation.setDirection(QVariantAnimation.Direction.Forward)

    def paintEvent(self, event: QEvent) -> None:
        # Get painter object
        painter = QPainter(self)

        # Set painter render hints
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Draw background
        ov_rect = QRectF(0, 0, self.width(), self.height())

        if self._ov_color:
            self._ov_color.setAlpha(self._ov_alpha)

            painter.setBrush(QBrush(self._ov_color))
            painter.setPen(QPen(Qt.GlobalColor.transparent))
        
        if self._radius <= 0:
            painter.drawRect(ov_rect.toAlignedRect())
        else:
            painter.drawRoundedRect(ov_rect.toAlignedRect(), self._radius, self._radius)

        # Create notification bubble clip path
        notif_bubble_clip_path = QPainterPath()
        notif_bubble_clip_rect = QRectF(self.width() / 2 - self._notif_gap,
                                        -self._notif_gap,
                                        self.width() / 2 + self._notif_gap * 2,
                                        self.height() / 2 + self._notif_gap * 2)
        
        notif_bubble_clip_path.addEllipse(notif_bubble_clip_rect.toAlignedRect())
        
        background_clip_path = QPainterPath()

        background_clip_path.addRect(ov_rect.toAlignedRect())

        # Set painter clip path
        if self._value > 0:
            painter.setClipPath(background_clip_path.subtracted(notif_bubble_clip_path))

        # Draw icon
        if self.icon():
            icon_size = QSizeF(self.iconSize().width() * self._icon_scale,
                               self.iconSize().height() * self._icon_scale)
            icon_rect = QRectF((self.width() - icon_size.width()) / 2.0,
                               (self.height() - icon_size.height()) / 2.0,
                               icon_size.width(),
                               icon_size.height())
        
            self.icon().paint(painter,
                              icon_rect.toAlignedRect(),
                              Qt.AlignmentFlag.AlignCenter,
                              QIcon.Mode.Normal,
                              QIcon.State.Off)
        
        # Reset clip path
        painter.setClipping(False)

        # Draw notification bubble
        if self._value > 0:
            notif_bubble_rect = QRectF(self.width() / 2,
                                       0,
                                       self.width() / 2,
                                       self.height() / 2)
            notif_bubble_color = self._notif_ov_color.lighter(self._notif_animation.currentValue())

            painter.setBrush(QBrush(notif_bubble_color))
            painter.setPen(QPen(Qt.GlobalColor.transparent))

            painter.drawEllipse(notif_bubble_rect.toAlignedRect())

            # Draw notification text
            notif_text_rect = QRectF(self.width() / 2,
                                     -1,
                                     self.width() / 2,
                                     self.height() / 2)
            notif_text_font = self.font()
            notif_text_font.setPixelSize(int(self.width() / 2.5))

            painter.setBrush(QBrush(Qt.GlobalColor.transparent))
            painter.setPen(QPen(self._notif_text_color))
            painter.setFont(notif_text_font)

            painter.drawText(notif_text_rect.toAlignedRect(),
                             Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap,
                             self.__get_short_value())

    def clear(self) -> None:
        self._value = 0

    @Property(QColor)
    def notif_ov_color(self) -> QColor:
        return self._notif_ov_color
    
    @notif_ov_color.setter
    def notif_ov_color(self, color: QColor) -> None:
        self._notif_ov_color = color
        self.update()
    
    @Property(QColor)
    def notif_text_color(self) -> QColor:
        return self._notif_text_color
    
    @notif_text_color.setter
    def notif_text_color(self, color: QColor) -> None:
        self._notif_text_color = color
        self.update()

    @Property(int)
    def notif_gap(self) -> int:
        return self._notif_gap
    
    @notif_gap.setter
    def notif_gap(self, value: int) -> None:
        self._notif_gap = value
        self.update()

    @Property(int)
    def notif_from(self) -> int:
        return self._notif_from
    
    @notif_from.setter
    def notif_from(self, value: int) -> None:
        self._notif_from = value
        self.__init_animation_properties()

    @Property(int)
    def notif_to(self) -> int:
        return self._notif_to
    
    @notif_to.setter
    def notif_to(self, value: int) -> None:
        self._notif_to = value
        self.__init_animation_properties()

    @Property(QEasingCurve)
    def notif_easing_curve(self) -> QEasingCurve:
        return self._notif_easing_curve
    
    @notif_easing_curve.setter
    def notif_easing_curve(self, easing_curve: QEasingCurve) -> None:
        self._notif_easing_curve = easing_curve
        self.__init_animation_properties()
    
    @Property(int)
    def notif_duration(self) -> int:
        return self._notif_duration
    
    @notif_duration.setter
    def notif_duration(self, duration: int) -> None:
        self._notif_duration = duration
        self.__init_animation_properties()

    @Property(int)
    def value(self) -> int:
        return self._value

    @value.setter
    def value(self, value: int) -> None:
        self._value = value
        self.value_changed.emit(value)
        self._notif_animation.start()
        self.update()
