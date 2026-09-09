#Ficha Livro e Ficha Autor

from PyQt6.QtWidgets import QMainWindow, QCompleter, QLineEdit, QSizePolicy, QToolButton, QMessageBox, QWidget
from PyQt6.QtCore import Qt, QTimer, QDate
from scripts.patchouli_knowledge import getIdiomas, insertFichaLivro, getColumn, getAutor, updateAutor, getLivro, updateLivro
from interfaces.ficha_livro import FichaLivroUI
from interfaces.ficha_autor import FichaAutorUI
from interfaces.flowLayout import FlowLayout


class FichaLivro(QMainWindow):
    def __init__(self):
        super().__init__()
        self.id= 0
        self.ui = FichaLivroUI()
        self.ui.setupUi(self)
        self.ui.cBoxIdioma.addItems(getIdiomas())         #Configuração de Idioma
        #AutoComplete p/ Autores, Categorias, Temas
        self.ui.edtLineAutor.setCompleter(self.autoComplete(getColumn('Autores','nome','Bibliotheca.db')))
        self.ui.edtLineCategoria.setCompleter(self.autoComplete(getColumn('Categorias','categoria','Bibliotheca.db')))
        self.ui.edtLineTema.setCompleter(self.autoComplete(getColumn('Temas','tema','Bibliotheca.db')))
        #Configuração dos Layouts onde aparecem Autores, Categorias e Temas adicionados na ficha do livro
        self.ui.wdtAutores.setLayout(FlowLayout(spacing=5))
        self.ui.wdtCategorias.setLayout(FlowLayout(spacing=5))
        self.ui.wdtTemas.setLayout(FlowLayout(spacing=5))
        #Adiciona Autores, Categorias e/ou Temas nos layouts supracitados ao apertar 'Enter'
        self.ui.edtLineAutor.returnPressed.connect(lambda: self.setChip(self.ui.wdtAutores.layout(), self.ui.edtLineAutor))
        self.ui.edtLineCategoria.returnPressed.connect(lambda: self.setChip(self.ui.wdtCategorias.layout(), self.ui.edtLineCategoria))
        self.ui.edtLineTema.returnPressed.connect(lambda: self.setChip(self.ui.wdtTemas.layout(), self.ui.edtLineTema))
        #Configuração de click dos botões
        self.ui.btnVoltar.clicked.connect(self.close)
        self.ui.btnConfirmar.clicked.connect(self.authentication)

        self.show()
    def autoComplete(self, lst:list[str]):
        completer = QCompleter(lst)
        completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        completer.setFilterMode(Qt.MatchFlag.MatchContains)
        return completer

    def setChip(self, layout: FlowLayout, editLine: QLineEdit | str):
        text = editLine.text().strip() if isinstance(editLine, QLineEdit) else editLine.strip()
        if not text:return

        btn = QToolButton()
        btn.setText(text)
        btn.setSizePolicy(QSizePolicy.Policy.Maximum,QSizePolicy.Policy.Fixed)
        btn.clicked.connect(lambda: self.removeChip(btn, layout))
        layout.addWidget(btn)

        if isinstance(editLine, QLineEdit): QTimer.singleShot(0, editLine.clear) #O QTimer garante que o editLine será apagado após a seleção via completer

    def removeChip(self, btn, layout):
        layout.removeWidget(btn)
        btn.deleteLater()

    def save(self):
        titulo, ptbr    = self.ui.edtLineTitulo.text(),     self.ui.edtLinePtBr.text()
        ano,   editora = self.ui.edtLineAnoPub.text(),      self.ui.edtLineEditora.text()
        idioma, obtido  = self.ui.cBoxIdioma.currentText(), self.ui.chkObtido.isChecked()

        autores, categorias, temas = self.getChips(self.ui.wdtAutores), self.getChips(self.ui.wdtCategorias), self.getChips(self.ui.wdtTemas)
        sobre = self.ui.txtEditSobre.toPlainText()

        if self.id:
            updateLivro(self.id,titulo, ptbr,idioma,ano,editora,sobre,obtido,autores,categorias,temas)
            self.close()
        else:
            insertFichaLivro(titulo, ptbr, ano, editora, idioma, obtido, sobre, autores, categorias, temas)
            self.clearForm()

    def getChips(self, wg:QWidget):
        return [widget.text() for i in range(wg.layout().count())
            if (widget := wg.layout().itemAt(i).widget()) is not None and isinstance(widget, QToolButton)]

    def authentication(self):
        if not self.ui.edtLineTitulo.text().strip():
            QMessageBox.warning(self, "Erro", "O campo Titulo é obrigatório.")
            self.ui.edtLineTitulo.setFocus()
            return
        if not self.hasToolButton(self.ui.wdtAutores.layout()):
            QMessageBox.warning(self, "Erro", "Adicione pelo menos um autor.")
            return
        if not self.hasToolButton(self.ui.wdtCategorias.layout()):
            QMessageBox.warning(self, "Erro", "Adicione pelo menos uma categoria.")
            return

        self.save()

    def hasToolButton(self, layout):
        return any(isinstance(layout.itemAt(i).widget(), QToolButton)for i in range(layout.count()))

    def clearForm(self):
        self.ui.edtLineTitulo.clear(), self.ui.edtLinePtBr.clear()
        self.ui.edtLineAnoPub.clear(),   self.ui.edtLineEditora.clear()

        self.ui.chkObtido.setChecked(False)
        self.ui.txtEditSobre.clear()

        if not self.ui.chkMassa.isChecked():
            self.ui.cBoxIdioma.setCurrentIndex(-1)

            self.ui.edtLineAutor.clear(), self.ui.edtLineCategoria.clear(), self.ui.edtLineTema.clear()
            self.clearLayout(self.ui.wdtAutores.layout())
            self.clearLayout(self.ui.wdtCategorias.layout())
            self.clearLayout(self.ui.wdtTemas.layout())

        self.ui.edtLineTitulo.setFocus()

    def clearLayout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if widget := item.widget(): widget.deleteLater()
            elif child := item.layout():self.clearLayout(child)

    def populate(self, id):
        self.ui.chkMassa.setVisible(0) #Torna o check de fichamento em massa invisível
        titulo, ptbr, idioma, ano, editora , sobre, obtido,  autores, categorias, temas = getLivro(id)
        if isinstance(autores, str): autores = [autores]
        if isinstance(categorias, str): categorias = [categorias]
        if isinstance(temas, str): temas = [temas]
        self.ui.edtLineTitulo.setText(titulo or ""), self.ui.edtLinePtBr.setText(ptbr or "")
        self.ui.edtLineAnoPub.setText(str(ano) or ""), self.ui.edtLineEditora.setText(editora or "")
        self.ui.cBoxIdioma.setCurrentText(idioma or ""), self.ui.chkObtido.setChecked(bool(obtido))
        self.ui.txtEditSobre.setPlainText(sobre or "")

        self.clearLayout(self.ui.wdtAutores.layout())
        self.clearLayout(self.ui.wdtCategorias.layout())
        self.clearLayout(self.ui.wdtTemas.layout())

        for autor in autores:
            self.setChip(self.ui.wdtAutores.layout(), autor)
        for categoria in categorias:
            self.setChip(self.ui.wdtCategorias.layout(), categoria)
        for tema in temas or []:
            self.setChip(self.ui.wdtTemas.layout(), tema)
        self.ui.edtLineAutor.clear(), self.ui.edtLineCategoria.clear(), self.ui.edtLineTema.clear()
        self.id = id

class FichaAutor(QMainWindow):
    def __init__(self, nome:str):
        super().__init__()
        self.ui = FichaAutorUI()
        self.ui.setupUi(self)
        self.id = getAutor(nome)

        self.populate()

        self.ui.btnVoltar.clicked.connect(self.close)
        self.ui.btnAtualizar.clicked.connect(lambda: self.auth_update())
        self.show()

    def populate(self):
        self.id, nome, nas, mor, nac, bio = self.id
        self.ui.edtNome.setText(nome), self.ui.edtNacio.setText(nac), self.ui.edtSobre.setText(bio)
        self.ui.edtVida.setText(nas), self.ui.edtMorte.setText(mor)

    def authData(self, campo):
        texto = campo.text().strip()
        if not texto:return True         # Campo vazio é permitido
        data = QDate.fromString(texto, "dd/MM/yyyy")
        return data.isValid()

    def auth_update(self):
        if not self.ui.edtNome.text().strip():         #Authentication
            QMessageBox.warning(self, "Erro", "O campo Nome é obrigatório.")
            self.ui.edtNome.setFocus()
            return

        if not self.authData(self.ui.edtVida):
            QMessageBox.warning(self,"Erro","A data de nascimento é inválida.")
            self.ui.edtVida.setFocus()
            return

        if not self.authData(self.ui.edtMorte):
            QMessageBox.warning(self,"Erro", "A data de falecimento é inválida.")
            self.ui.edtMorte.setFocus()
            return


        updateAutor(self.id, self.ui.edtNome.text(), self.ui.edtVida.text(), self.ui.edtMorte.text(), self.ui.edtNacio.text(),self.ui.edtSobre.toPlainText())
        self.close()