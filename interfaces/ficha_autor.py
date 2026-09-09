#Gerado pelo PyQt6 UI code generator 6.11.0 a partir de ficha_autor.ui, mas com algumas alterações do desenvolvedor
from PyQt6 import QtCore, QtWidgets
from interfaces.edtLineData import DateLineEdit #Alteração minha

class FichaAutorUI(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("Ficha Autor")
        MainWindow.resize(731, 516)
        MainWindow.setStyleSheet("QWidget{\n"
"    margin:0.5em;\n"
"    background-color:#1e2b62\n"
"}\n"
"\n"
"QLineEdit{\n"
"    height:2em;\n"
"    font-size:15px;\n"
"    padding: 0 1em;\n"
"    background-color:#9ea3c0;\n"
"    color:red;\n"
"    border: 3px solid white;\n"
"    border-radius:8px;\n"
"    placeholder-text-color:white;\n"
"} QLineEdit:focus{\n"
"    border: 3px solid #458e71;\n"
"}\n"
"QTextEdit{\n"
"    font-size:15px;\n"
"    background-color:#9ea3c0;\n"
"    color:red;\n"
"    border: 3px solid white;\n"
"    border-radius:8px;\n"
"    placeholder-text-color:white;\n"
"} QTextEdit:focus{\n"
"    border: 3px solid #458e71;\n"
"}\n"
"\n"
"QPushButton{\n"
"    height:2em;\n"
"    font-size:15px;\n"
"    background-color:#9ea3c0;\n"
"    color:white;\n"
"    border: 3px solid white;\n"
"    border-radius:16px;\n"
"} QPushButton:hover, \n"
"QPushButton:focus{\n"
"    background-color:#3d5989;\n"
"    color:red;\n"
"    border: 3px solid #458e71;\n"
"}\n"
"\n"
"")
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout_2 = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.edtVida = DateLineEdit(parent=self.centralwidget)
        self.edtVida.setObjectName("edtVida")
        self.horizontalLayout.addWidget(self.edtVida)
        self.edtMorte = DateLineEdit(parent=self.centralwidget)
        self.edtMorte.setObjectName("edtMorte")
        self.horizontalLayout.addWidget(self.edtMorte)
        self.edtNacio = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.edtNacio.setText("")
        self.edtNacio.setObjectName("edtNacio")
        self.horizontalLayout.addWidget(self.edtNacio)
        self.gridLayout.addLayout(self.horizontalLayout, 1, 0, 1, 1)
        self.edtNome = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.edtNome.setObjectName("edtNome")
        self.gridLayout.addWidget(self.edtNome, 0, 0, 1, 1)
        self.edtSobre = QtWidgets.QTextEdit(parent=self.centralwidget)
        self.edtSobre.setTabChangesFocus(True)
        self.edtSobre.setObjectName("edtSobre")
        self.gridLayout.addWidget(self.edtSobre, 2, 0, 1, 1)
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.btnVoltar = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnVoltar.setObjectName("btnVoltar")
        self.horizontalLayout_3.addWidget(self.btnVoltar)
        self.btnAtualizar = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnAtualizar.setObjectName("btnAtualizar")
        self.horizontalLayout_3.addWidget(self.btnAtualizar)
        self.gridLayout.addLayout(self.horizontalLayout_3, 3, 0, 1, 1)
        self.gridLayout_2.addLayout(self.gridLayout, 0, 0, 1, 1)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        MainWindow.setTabOrder(self.edtNome, self.edtVida)
        MainWindow.setTabOrder(self.edtVida, self.edtMorte)
        MainWindow.setTabOrder(self.edtMorte, self.edtNacio)
        MainWindow.setTabOrder(self.edtNacio, self.edtSobre)
        MainWindow.setTabOrder(self.edtSobre, self.btnVoltar)
        MainWindow.setTabOrder(self.btnVoltar, self.btnAtualizar)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Ficha Autor"))
        self.edtVida.setPlaceholderText(_translate("MainWindow", "Nascimento"))
        self.edtMorte.setPlaceholderText(_translate("MainWindow", "Morte"))
        self.edtNacio.setPlaceholderText(_translate("MainWindow", "Nacionalidade"))
        self.edtNome.setPlaceholderText(_translate("MainWindow", "Nome"))
        self.edtSobre.setPlaceholderText(_translate("MainWindow", "Sobre..."))
        self.btnVoltar.setText(_translate("MainWindow", "Voltar"))
        self.btnAtualizar.setText(_translate("MainWindow", "Atualizar"))
