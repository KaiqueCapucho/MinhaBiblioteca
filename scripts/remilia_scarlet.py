from PyQt6 import uic
from scripts.sakuya_izayoi import FichaLivro
from PyQt6.QtWidgets import QWidget, QListWidgetItem
from PyQt6.QtCore import pyqtSignal
from scripts.patchouli_knowledge import getLivrosByCategory, getLivrosByAutor, getLivrosByTema

class LivrosWidget(QWidget): #Esse daqui vai para a Remilia
    def __init__(self, parent=None):
        self.selCommand = [getLivrosByCategory,getLivrosByAutor,getLivrosByTema] #guarda uma referência (ponteiro) de cada função

        super().__init__(parent)
        uic.loadUi("./interfaces-ui/mainLivros.ui", self)
        self.count.setVisible(0)
        #self.ui.setupUi(self)

    def populateList(self, valor, type):
        self.count.setVisible(0)
        self.clearListWidget()
        for book in self.selCommand[valor](type):
            livro = BookElement(*book)  # classe da remilia_scarlet
            self.lstWidget.addItem(livro.container)
            self.lstWidget.setItemWidget(livro.container, livro)
        self.configCount()

    def configCount(self):
        self.count.setVisible(1)
        self.count.setText(f'{self.lstWidget.count()} Livro(s)  ')
    def clearListWidget(self):
        self.lstWidget.clear()

class ClickableWidget(QWidget):
    clicked = pyqtSignal()
    def mousePressEvent(self, event):
        self.clicked.emit()
        super().mousePressEvent(event)

class BookElement(ClickableWidget):
    def __init__(self,id:int, title: str, ptbr: str, obt:bool, aut: str,cat: str,parent=None):
        super().__init__(parent)
        uic.loadUi("./interfaces-ui/lst_livro.ui", self)
        #self.ui.setupUi(self)

        self.id = id
        self.container = QListWidgetItem()              #p/ configurar opções de visualização (listView, gridView)
        self.container.setSizeHint(self.sizeHint())

        self.title.setText(title or ptbr)
        self.ptbr.setText(ptbr)
        self.ptbr.setVisible(bool(title and ptbr))


        if obt: self.setStyleSheet("""#form{border: 3px solid white;border-radius:16px; background-color:#b9c6fb ;}""")

        self.autores.setText(aut)
        self.categorias.setText(cat)

        self.clicked.connect(self.openFichaLivro)

    def openFichaLivro(self):
        livro = FichaLivro()
        livro.populate(self.id)
