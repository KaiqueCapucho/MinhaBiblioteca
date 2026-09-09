#Gerado pelo PyQt6 UI code generator 6.11.0 a partir de ficha_livro.ui, mas com algumas alterações do desenvolvedor
from PyQt6 import QtCore, QtWidgets

class FichaLivroUI(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("Ficha Livro")
        MainWindow.resize(841, 771)
        MainWindow.setStyleSheet("QWidget{\n"
"    margin:0.5em;\n"
"    background-color:#1e2b62}\n"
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
"\n"
"QComboBox{\n"
"    height:2em;\n"
"    font-size:15px;\n"
"    padding: 0 1em;\n"
"    background-color:#9ea3c0;\n"
"    color:red;\n"
"    border: 3px solid white;\n"
"    border-radius:8px;\n"
"    placeholder-text-color:white;\n"
"} QComboBox:focus{\n"
"    border: 3px solid #458e71;\n"
"} QComboBox::drop-down {\n"
"    width: 2.2em;\n"
"    background-color: #3d5989;\n"
"    border-left: 1px solid white;\n"
"    border-radius: 0 5px 5px 0;\n"
"    margin: 1px;\n"
"}QComboBox::drop-down:hover {\n"
"    background-color: #458e71;\n"
"}QComboBox::drop-down:pressed {\n"
"    background-color: #356b55;\n"
"}QComboBox QAbstractItemView {\n"
"    background-color: #9ea3c0;\n"
"    color: white;\n"
"}\n"
"\n"
"QCheckBox{\n"
"    height:2em;\n"
"    font-size:15px;\n"
"    padding: 0 1em;\n"
"    background-color:#9ea3c0;\n"
"    color:white;\n"
"    border: 3px solid white;\n"
"    border-radius:8px;\n"
"} QCheckBox:focus{\n"
"    border: 3px solid #458e71;\n"
"} QCheckBox:checked{\n"
"    color:red;\n"
"}\n"
"\n"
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
"QToolButton{\n"
"    background-color:#9ea3c0;\n"
"    color:red;\n"
"    border: 1px solid black;\n"
"    border-radius:16px;\n"
"} QToolButton:hover{\n"
"    background-color:#3d5989;\n"
"    border: 1px solid #458e71;\n"
"}\n"
"")
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout_2 = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.layoutData = QtWidgets.QVBoxLayout()
        self.layoutData.setSpacing(0)
        self.layoutData.setObjectName("layoutData")
        self.edtLineTitulo = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.edtLineTitulo.setText("")
        self.edtLineTitulo.setObjectName("edtLineTitulo")
        self.layoutData.addWidget(self.edtLineTitulo)
        self.edtLinePtBr = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.edtLinePtBr.setText("")
        self.edtLinePtBr.setObjectName("edtLinePtBr")
        self.layoutData.addWidget(self.edtLinePtBr)
        self.layoutDatEdt = QtWidgets.QHBoxLayout()
        self.layoutDatEdt.setSpacing(0)
        self.layoutDatEdt.setObjectName("layoutDatEdt")
        self.edtLineAnoPub = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.edtLineAnoPub.setObjectName("edtLineAno")
        self.layoutDatEdt.addWidget(self.edtLineAnoPub)
        self.edtLineEditora = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.edtLineEditora.setObjectName("edtLineEditora")
        self.layoutDatEdt.addWidget(self.edtLineEditora)
        self.cBoxIdioma = QtWidgets.QComboBox(parent=self.centralwidget)
        self.cBoxIdioma.setMinimumSize(QtCore.QSize(0, 0))
        self.cBoxIdioma.setEditable(True)
        self.cBoxIdioma.lineEdit().setPlaceholderText("Idioma")
        self.cBoxIdioma.setDuplicatesEnabled(False)
        self.cBoxIdioma.setObjectName("cBoxIdioma")
        self.layoutDatEdt.addWidget(self.cBoxIdioma)
        self.chkObtido = QtWidgets.QCheckBox(parent=self.centralwidget)
        self.chkObtido.setObjectName("chkObtido")
        self.layoutDatEdt.addWidget(self.chkObtido)
        self.layoutData.addLayout(self.layoutDatEdt)
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        self.edtLineAutor = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.edtLineAutor.setObjectName("edtLineAutor")
        self.gridLayout.addWidget(self.edtLineAutor, 0, 1, 1, 1)
        self.edtLineTema = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.edtLineTema.setObjectName("edtLineTema")
        self.gridLayout.addWidget(self.edtLineTema, 0, 3, 1, 1)
        self.edtLineCategoria = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.edtLineCategoria.setObjectName("edtLineCategoria")
        self.gridLayout.addWidget(self.edtLineCategoria, 0, 2, 1, 1)
        self.wdtAutores = QtWidgets.QWidget(parent=self.centralwidget)
        self.wdtAutores.setMinimumSize(QtCore.QSize(0, 60))
        self.wdtAutores.setObjectName("wdtAutores")
        self.gridLayout.addWidget(self.wdtAutores, 1, 1, 1, 1)
        self.wdtCategorias = QtWidgets.QWidget(parent=self.centralwidget)
        self.wdtCategorias.setMinimumSize(QtCore.QSize(0, 60))
        self.wdtCategorias.setObjectName("wdtCategorias")
        self.gridLayout.addWidget(self.wdtCategorias, 1, 2, 1, 1)
        self.wdtTemas = QtWidgets.QWidget(parent=self.centralwidget)
        self.wdtTemas.setMinimumSize(QtCore.QSize(0, 60))
        self.wdtTemas.setObjectName("wdtTemas")
        self.gridLayout.addWidget(self.wdtTemas, 1, 3, 1, 1)
        self.layoutData.addLayout(self.gridLayout)
        self.txtEditSobre = QtWidgets.QTextEdit(parent=self.centralwidget)
        self.txtEditSobre.setEnabled(True)
        self.txtEditSobre.setMaximumSize(QtCore.QSize(16777215, 16777215))
        self.txtEditSobre.setTabChangesFocus(True)
        self.txtEditSobre.setObjectName("txtEditSobre")
        self.layoutData.addWidget(self.txtEditSobre)
        self.gridLayout_2.addLayout(self.layoutData, 0, 0, 1, 1)
        self.layoutButtons = QtWidgets.QHBoxLayout()
        self.layoutButtons.setContentsMargins(-1, 10, -1, -1)
        self.layoutButtons.setSpacing(0)
        self.layoutButtons.setObjectName("layoutButtons")
        self.btnVoltar = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnVoltar.setObjectName("btnVoltar")
        self.layoutButtons.addWidget(self.btnVoltar)
        self.chkMassa = QtWidgets.QCheckBox(parent=self.centralwidget)
        self.chkMassa.setObjectName("chkMassa")
        self.layoutButtons.addWidget(self.chkMassa)
        self.btnConfirmar = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnConfirmar.setObjectName("btnConfirmar")
        self.layoutButtons.addWidget(self.btnConfirmar)
        self.gridLayout_2.addLayout(self.layoutButtons, 1, 0, 1, 1)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Ficha Livro"))
        self.edtLineTitulo.setPlaceholderText(_translate("MainWindow", "Titulo original"))
        self.edtLinePtBr.setPlaceholderText(_translate("MainWindow", "Titulo Traduzido"))
        self.edtLineAnoPub.setPlaceholderText(_translate("MainWindow", "Ano de Publicação"))
        self.edtLineEditora.setPlaceholderText(_translate("MainWindow", "Editora"))
        self.cBoxIdioma.setPlaceholderText(_translate("MainWindow", "Idioma"))
        self.chkObtido.setText(_translate("MainWindow", "Obtido?"))
        self.edtLineAutor.setPlaceholderText(_translate("MainWindow", "Autor"))
        self.edtLineTema.setPlaceholderText(_translate("MainWindow", "Tema"))
        self.edtLineCategoria.setPlaceholderText(_translate("MainWindow", "Categoria"))
        self.txtEditSobre.setPlaceholderText(_translate("MainWindow", "Sobre"))
        self.btnVoltar.setText(_translate("MainWindow", "Voltar"))
        self.chkMassa.setText(_translate("MainWindow", "Fichamento em Massa"))
        self.btnConfirmar.setText(_translate("MainWindow", "Confirmar"))
