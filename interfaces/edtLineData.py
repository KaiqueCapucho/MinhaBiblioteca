from PyQt6.QtCore import QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtWidgets import QLineEdit


class DateLineEdit(QLineEdit):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setValidator(QRegularExpressionValidator(QRegularExpression(r"\d{0,8}"),self))

        self.textChanged.connect(self.formatar_data)

    def formatar_data(self, texto):
        # Remove as barras que já existirem
        numeros = texto.replace("/", "")[:8]

        if len(numeros) > 4:
            formatado = (
                numeros[:2] + "/" +
                numeros[2:4] + "/" +
                numeros[4:]
            )
        elif len(numeros) > 2:
            formatado = (
                numeros[:2] + "/" +
                numeros[2:]
            )
        else:
            formatado = numeros

        # Evita disparar textChanged novamente
        if formatado != texto:
            self.blockSignals(True)
            self.setText(formatado)
            self.blockSignals(False)
