#Dialogs
from PyQt6.QtWidgets import QDialog, QPushButton, QListWidgetItem
from interfaces.select_dialog import SelectDialogUi
from scripts.patchouli_knowledge import getColumn

#Violet-LightBlue-green-yellow-orange-pink-red
cores = ['#5628bf','#a3edee','#5bd35a','#d1c344','#dc7029','#d32d81','#f41f12']
column =[('Categorias', 'categoria'), ('Autores', 'nome'), ('Temas', 'tema')]

class SelectDialog(QDialog):
    def __init__(self, i:int=1):
        super().__init__()
        self.ui = SelectDialogUi()
        self.ui.setupUi(self)

        self.list=getColumn(*column[i]) #Define se a lista do dialog é de categorias (i=0), autores (i=1), ou temas (i=2)
        self.returnValue= ''
        for i, valor in enumerate(self.list): #gera lista de valores do dialog
            self.item = QListWidgetItem(self.ui.listWidget)
            self.btn = QPushButton(valor) #Já atribui valor (cat, aut ou tem) ao texto do botão
            cor = cores[i % len(cores)]
            self.setBtnStyle(cor)
            self.item.setSizeHint(self.btn.sizeHint())
            self.btn.clicked.connect(lambda checked=False, v=valor: self.getCategory(v))
            self.ui.listWidget.setItemWidget(self.item,self.btn)

        self.ui.lineEdit.textChanged.connect(self.listFilter)
    def getCategory(self, category:str):
        self.returnValue= category
        self.accept()

    def listFilter(self, txt:str):
        for i in range(self.ui.listWidget.count()):
            item = self.ui.listWidget.item(i)
            button = self.ui.listWidget.itemWidget(item)
            if button: item.setHidden(txt.lower() not in button.text().lower())

    def setBtnStyle(self,cor:str):
        self.btn.setStyleSheet(f"""QPushButton{{
            color:black;    font-weight:bold;   font-size:15px; min-height:30px;    margin: 4px 0;  background-color: {cor};  }}""")