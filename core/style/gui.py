from typing import Optional, Union
from PySide6.QtCore import Qt, QSizeF, QSize
from PySide6.QtGui import QColor, QPixmap, QIcon, QPainter


def change_icon_color(icon: Union[str, QIcon, QPixmap],
                      color: Union[tuple, list, str, QColor],
                      opacity: Optional[Union[int, float]] = None,
                      base_size: Optional[Union[QSizeF, QSize]] = QSize(256, 256)) -> QIcon:
    if isinstance(icon, str):
        icon_pixmap = QPixmap(icon).scaled(base_size.toSize(), Qt.TransformationMode.SmoothTransformation)
    else:
        icon_pixmap = icon.pixmap(base_size.toSize() if isinstance(base_size, QSizeF) else base_size)

    if opacity:
        color.setAlpha(opacity)

    painter = QPainter(icon_pixmap)
    painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
        
    painter.fillRect(icon_pixmap.rect(), color)

    painter.end()

    return QIcon(icon_pixmap)


def change_pixmap_color(pixmap: Union[QPixmap, str],
                        color: Union[QColor, tuple, list, str]) -> QPixmap:
    if isinstance(pixmap, str):
        pixmap = QPixmap(pixmap)

    if isinstance(color, Union[tuple, list]):
        color = QColor(*color)
    
    elif isinstance(color, str):
        color = QColor(color)
    
    painter = QPainter(pixmap)
    painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)

    painter.fillRect(pixmap.rect(), color)

    painter.end()

    return pixmap
