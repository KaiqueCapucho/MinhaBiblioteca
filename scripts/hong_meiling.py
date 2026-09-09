#Tela Principal
import sys
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QDialog, QButtonGroup
from scripts.flandre_scarlet import SelectDialog
from scripts.remilia_scarlet import LivrosWidget
from scripts.sakuya_izayoi   import FichaAutor, FichaLivro
from os import chdir
from pathlib import Path

class MainActivity(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./interfaces-ui/main_screen.ui", self)
        self.valor = 0

        #Configuração da tela principal (remilia_scarlet.py)
        self.livroWidget = LivrosWidget()
        self.mainWidget.layout().addWidget(self.livroWidget)

        #Config do header e seus componentes
        self.sideButton.clicked.connect(lambda: self.sideMenu.setVisible(not self.sideMenu.isVisible())) #Config do botão do menu lateral
        self.btnSelect.clicked.connect(lambda:self.configSelectDialog()) #Config do botão central do header

        #Configuração do menu lateral e seus componentes
        self.sideMenu.setVisible(0)
        self.selBtnGroup = self.groupSelectButtons()                  #Botões laterais de 'selecionar p/...'
        self.btnAddLivro.clicked.connect(lambda: FichaLivro())       #Botão de adicionar livros #classe da sakuya_izayoi
        self.btnAltAut.clicked.connect(self.configAutorDialog)

    def groupSelectButtons(self): #Grupo dos botões de select p/categoria, p/autor, p/tema (esse grupo configura qual deles está tickado)
        group = QButtonGroup(self)
        group.addButton(self.btnSelCat, 0), group.addButton(self.btnSelAut,1), group.addButton(self.btnSelTem, 2)
        group.idClicked.connect(self.setValor)
        return group

    def setValor(self, valor): #Executada quando um botão selecionar p/... é clicado
        self.valor = valor
        self.btnSelect.setText(self.selBtnGroup.button(valor).text())
        self.livroWidget.clearListWidget()
        self.sideMenu.setVisible(False)

    def configSelectDialog(self):
        dialog = SelectDialog(self.valor)           #classe da flandre_scarlet
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.btnSelect.setText(dialog.returnValue)
            self.livroWidget.populateList(self.valor, dialog.returnValue)

    def configAutorDialog(self):
        dialog = SelectDialog()                     #classe da flandre_scarlet
        if dialog.exec() == QDialog.DialogCode.Accepted:
            FichaAutor(dialog.returnValue)          #classe da sakuya_izayoi


#-----Executa a Aplicação
chdir(Path(__file__).resolve().parent.parent) #Muda o cwd p/ a pasta raíz do projeto
app = QApplication(sys.argv)
MainActivity().show()
sys.exit(app.exec())