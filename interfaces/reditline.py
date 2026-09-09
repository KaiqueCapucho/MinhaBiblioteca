from PyQt6.QtWidgets import QLineEdit
from PyQt6.QtGui import QPainter, QPen, QColor
from PyQt6.QtCore import QRectF

class REditLine(QLineEdit):
    def paintEvent(self, event):
        super().paintEvent(event)        # Desenha o QLineEdit normalmente
        painter = QPainter(self)         # Cria o pintor
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)         # Suaviza os cantos

        pen = QPen(QColor("#ffff6a"))  #Caneta
        pen.setWidth(3)
        painter.setPen(pen)

        # Retângulo 5 pixels para dentro
        rect = QRectF(self.rect()).adjusted(5, 5, -5, -5)

        # Desenha a borda arredondada
        painter.drawRoundedRect(rect,5,5)
        painter.end()