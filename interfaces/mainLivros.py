from PyQt6 import QtCore, QtWidgets

class MainLivros(object):
    def setupUi(self, MainLivros):
        MainLivros.setObjectName("MainLivros")
        MainLivros.resize(987, 710)
        MainLivros.setStyleSheet("#MainLivros{\n"
"background-color:#e33357\n"
"}\n"
"QLabel {\n"
"    background-color: white;\n"
"    color: black;\n"
"    padding: 5px;\n"
"}")
        self.verticalLayout = QtWidgets.QVBoxLayout(MainLivros)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.topLayout = QtWidgets.QHBoxLayout()
        self.topLayout.setObjectName("topLayout")
        self.checkBox = QtWidgets.QCheckBox(parent=MainLivros)
        self.checkBox.setObjectName("checkBox")
        self.topLayout.addWidget(self.checkBox)
        self.pushButton = QtWidgets.QPushButton(parent=MainLivros)
        self.pushButton.setObjectName("pushButton")
        self.topLayout.addWidget(self.pushButton)
        self.verticalLayout.addLayout(self.topLayout)
        self.lstWidget = QtWidgets.QListWidget(parent=MainLivros)
        self.lstWidget.setObjectName("lstWidget")
        self.verticalLayout.addWidget(self.lstWidget)
        self.bottomLayout = QtWidgets.QHBoxLayout()
        self.bottomLayout.setObjectName("bottomLayout")
        spacerItem = QtWidgets.QSpacerItem(0, 0, QtWidgets.QSizePolicy.Policy.Expanding, QtWidgets.QSizePolicy.Policy.Minimum)
        self.bottomLayout.addItem(spacerItem)
        self.count = QtWidgets.QLabel(parent=MainLivros)
        self.count.setEnabled(True)
        self.count.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.count.setAlignment(QtCore.Qt.AlignmentFlag.AlignRight|QtCore.Qt.AlignmentFlag.AlignTrailing|QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.count.setObjectName("count")
        self.bottomLayout.addWidget(self.count)
        self.verticalLayout.addLayout(self.bottomLayout)

        self.retranslateUi(MainLivros)
        QtCore.QMetaObject.connectSlotsByName(MainLivros)

    def retranslateUi(self, MainLivros):
        _translate = QtCore.QCoreApplication.translate
        MainLivros.setWindowTitle(_translate("MainLivros", "Minha Janela"))
        self.checkBox.setText(_translate("MainLivros", "Ativar"))
        self.pushButton.setText(_translate("MainLivros", "Filter"))
        self.count.setText(_translate("MainLivros", "Count Livros"))
