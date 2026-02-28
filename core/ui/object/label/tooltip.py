# Import modules
from typing import Optional
from PySide6.QtGui import QPainter, QPainterPath, QBrush, QPen, QCursor
from PySide6.QtWidgets import QApplication, QLabel, QWidget, QGraphicsOpacityEffect
from PySide6.QtCore import Qt, QEvent, QPropertyAnimation, QEasingCurve, QPoint, QRect, Property


# Tooltip class
class ToolTip(QLabel):
    def __init__(self, content: str, parent: Optional[QWidget] = None) -> None:
        super().__init__(content, parent)

        # Set widget flags and attributes
        self.setWindowFlags(Qt.WindowType.ToolTip | Qt.WindowType.FramelessWindowHint | Qt.WindowType.NoDropShadowWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # Set opacity effect
        effect = QGraphicsOpacityEffect(self)
        effect.setOpacity(0.0)

        self.setGraphicsEffect(effect)

        # Animation properties
        self._easing_curve = QEasingCurve.Type.OutCubic
        self._duration = 250 # In ms

        # Create animation and init properties
        self._animation = QPropertyAnimation(effect, b"opacity")
        self._animation.finished.connect(self._fade_hide)

        self._init_animation_properties()

        self.setStyleSheet("padding: 5px")

    def _init_animation_properties(self) -> None:
        self._animation.setStartValue(0.0)
        self._animation.setEndValue(1.0)
        self._animation.setEasingCurve(self._easing_curve)
        self._animation.setDuration(self._duration)

    def _fade_hide(self) -> None:
        if self._animation.direction() == QPropertyAnimation.Direction.Backward:
            super().hide()

    def _move_to_cursor(self) -> None:
        cursor_point = QCursor.pos()

        offset_x = -self.width() / 2
        offset_y = 5

        parent_pos = self.parentWidget().mapToGlobal(QPoint(0, 0))
        parent_size = self.parentWidget().size()

        self.move(QPoint(parent_pos.x() + parent_size.width() / 2 + offset_x,
                         parent_pos.y() + parent_size.height() + offset_y))

    def paintEvent(self, event: QEvent) -> None:

        arrow_size = 5
        radius = 5

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.setBrush(QBrush(Qt.GlobalColor.red))
        painter.setPen(Qt.PenStyle.NoPen)

        arrow_path = QPainterPath()
        arrow_path.moveTo(QPoint(self.width() / 2, 0))
        arrow_path.lineTo(QPoint(self.width() / 2 - arrow_size / 2, arrow_size))
        arrow_path.lineTo(QPoint(self.width() / 2 + arrow_size / 2, arrow_size))
        arrow_path.lineTo(QPoint(self.width() / 2, 0))

        background_path = QPainterPath()
        background_path.addRoundedRect(QRect(0, arrow_size, self.width(), self.height() - arrow_size), radius, radius)

        background_path.addPath(arrow_path)

        painter.drawPath(background_path)

        super().paintEvent(event)

    def show(self) -> None:
        # Move to cursor
        self._move_to_cursor()

        # Start animation
        self._animation.setDirection(QPropertyAnimation.Direction.Forward)
        self._animation.start()
        
        # Show widget
        super().show()

    def hide(self) -> None:
        # Start animation
        self._animation.setDirection(QPropertyAnimation.Direction.Backward)
        self._animation.start()

    @Property(QEasingCurve)
    def easing_curve(self) -> QEasingCurve:
        return self._easing_curve
    
    @easing_curve.setter
    def easing_curve(self, value: QEasingCurve) -> None:
        self._easing_curve = value
        self._init_animation_properties()
    
    @Property(int)
    def duration(self) -> int:
        return self._duration

    @duration.setter
    def duration(self, value: int) -> None:
        self._duration = value
        self._init_animation_properties()
    