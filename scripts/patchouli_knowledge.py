#Manipulação do Banco de dados
import sqlite3, os, pandas

def drop(bd='./Bibliotheca.db'):
    if os.path.exists(bd):os.remove(bd)
    else: print(f"O arquivo {bd} não foi encontrado.")

def create(bd='./Bibliotheca.db'):
    conn = sqlite3.connect(bd)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    cursor.execute('''CREATE TABLE IF NOT EXISTS Livros (_id INTEGER PRIMARY KEY AUTOINCREMENT, 
    titulo_original STRING, titulo_pt_br STRING NOT NULL, idioma STRING NOT NULL, ano_pub INTEGER,
    editora STRING, descricao STRING, obtido BOOLEAN);''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS Autores (_id INTEGER PRIMARY KEY AUTOINCREMENT, 
        nome STRING COLLATE NOCASE UNIQUE, nascimento STRING, morte STRING, nacionalidade STRING, biografia STRING);''')
    cursor.execute(''' CREATE TABLE IF NOT EXISTS Categorias (_id INTEGER PRIMARY KEY AUTOINCREMENT, 
    categoria STRING UNIQUE NOT NULL);''')

    cursor.execute(''' CREATE TABLE IF NOT EXISTS Temas (_id INTEGER PRIMARY KEY AUTOINCREMENT,
     tema STRING UNIQUE NOT NULL);''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Livros_Temas (
        livro_id INTEGER, tema_id INTEGER, PRIMARY KEY (livro_id, tema_id),
        FOREIGN KEY (livro_id) REFERENCES Livros(_id) ON DELETE CASCADE ON UPDATE CASCADE,
        FOREIGN KEY (tema_id) REFERENCES Temas(_id)   ON DELETE CASCADE ON UPDATE CASCADE);''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Livros_Autores (
        livro_id INTEGER, autor_id INTEGER, PRIMARY KEY (livro_id, autor_id),
        FOREIGN KEY (livro_id) REFERENCES Livros(_id)   ON DELETE CASCADE ON UPDATE CASCADE,
        FOREIGN KEY (autor_id) REFERENCES Autores(_id)  ON DELETE CASCADE ON UPDATE CASCADE);''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Livros_Categorias (
        livro_id INTEGER, categoria_id INTEGER, PRIMARY KEY (livro_id, categoria_id),
        FOREIGN KEY (livro_id) REFERENCES Livros(_id) ON DELETE CASCADE ON UPDATE CASCADE,
        FOREIGN KEY (categoria_id) REFERENCES Categorias(_id) ON DELETE CASCADE ON UPDATE CASCADE);''')
    conn.commit()
    cursor.close(),conn.close()

def insertTable(excel:str, bd='./Bibliotheca.db'):
    with pandas.ExcelFile(excel) as file: sheet = pandas.read_excel(file, sheet_name='Livros')
    sheet = sheet.fillna("")
    dic = {col.lower(): list(sheet[col]) for col in sheet.columns}
    conn = sqlite3.connect(bd)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    for livros in map(list, zip(*dic.values())):
        livros = ['' if item == '\\' else item for item in livros]
        titulo, ptbr, idioma, autores, categorias, descricao = livros
        autores,categorias = autores.split('&'),categorias.split('&') #lista de autores, categorias p/livro

        #Adiciona as categorias, substitui seu id na lista de categorias p/livro
        for i, c in enumerate(categorias):
            try:
                cursor.execute('INSERT INTO Categorias (categoria) VALUES (?)', (c.strip(),))
                categorias[i] = cursor.lastrowid
            except sqlite3.IntegrityError:
                # Se a categoria já estiver no bd ele coleta seu id
                categorias[i] = cursor.execute("SELECT _id FROM Categorias WHERE categoria = ?", (c.strip(),)).fetchone()[0]

        # Adiciona os autores, substitui seu id na lista de autores p/livro
        for i, a in enumerate(autores):
            try:
                cursor.execute('INSERT INTO Autores (nome) VALUES (?)', (a.strip(),))
                autores[i] = cursor.lastrowid
            except sqlite3.IntegrityError:  # Se o autor já estiver no bd ele coleta seu id
                autores[i] = cursor.execute("SELECT _id FROM Autores WHERE nome = ?", (a.strip(),)).fetchone()[0]

        try:
            #Esse str(livro) é para os casos em que o nome do livro é somente um número. (1984 de Orwell, por exemplo)
            cursor.execute('''INSERT INTO Livros (titulo_original, titulo_pt_br, idioma, obtido, descricao)
                            VALUES (?,?,?,?,?)''', (str(titulo).strip(), str(ptbr).strip(), idioma.strip(),0, descricao))
            titulo = cursor.lastrowid
        except Exception as e:print(f'Erro no try do Livro. {e}')

        #Faz os vínculos entre as tabelas
        for cat in categorias:
            cursor.execute('''INSERT INTO Livros_Categorias  VALUES (?,?)''', (titulo, cat))
        for autor in autores:
            cursor.execute('''INSERT INTO Livros_Autores VALUES (?,?)''', (titulo, autor))

        conn.commit()

    cursor.close()
    conn.close()

def insertFichaLivro(titulo:str, ptbr:str, data:str, edi:str, idi:str, obt:bool, des:str, aut:list[str], cat:list[str], tem:list[str], bd='./Bibliotheca.db'):
    #Filtragem
    print('ok1')
    ano = int(data) if data.strip() else None  # Ano de publicação

    with sqlite3.connect(bd) as conn:
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        # Insere autores e categorias no bd (se não houver) e recupera o ID deles
        aut = [getID(cursor, "Autores", "nome", a) for a in aut]
        cat = [getID(cursor, "Categorias", "categoria", c) for c in cat]
        print('ok2')
        # Insere livro
        cursor.execute("""INSERT INTO Livros (titulo_original,titulo_pt_br,idioma,ano_pub,editora,descricao,obtido)
            VALUES (?, ?, ?, ?, ?, ?, ?)""", (titulo.strip(), ptbr.strip(),idi, ano,edi.strip(),des.strip(),obt))

        livroID = cursor.lastrowid

        # Relaciona autores, categorias
        cursor.executemany("INSERT INTO Livros_Autores (livro_id, autor_id) VALUES (?, ?)",[(livroID, autID) for autID in aut])

        cursor.executemany("INSERT INTO Livros_Categorias (livro_id, categoria_id) VALUES (?, ?)",[(livroID, catID) for catID in cat])

        #Adiciona o Tema, se houver (segue a mesma linha de autores e categorias, mas está escrito de forma super compacta)
        if tem: cursor.executemany("INSERT INTO Livros_Temas (livro_id, tema_id) VALUES (?, ?)",
                                   [(livroID, temID) for temID in [getID(cursor,"Temas", "tema", t) for t in tem]])
#Auxiliar da função insertFichaLivro; insere autor, categoria, ou tema na tabela correspondente e recupera o ID em questão
def getID(cursor: sqlite3.Cursor, tabela: str, coluna: str, valor: str):
    id = cursor.execute(f"SELECT _id FROM {tabela} WHERE {coluna} = ?",(valor.strip(),)).fetchone()
    if id is not None: return id[0]
    cursor.execute(f"INSERT INTO {tabela} ({coluna}) VALUES (?)",(valor.strip(),))
    return cursor.lastrowid

def getColumn(table:str, colum:str,bd:str='./Bibliotheca.db'):
    with sqlite3.connect(bd) as conn:
        cur = conn.execute(f"SELECT {colum} from {table} ORDER BY {colum} ASC").fetchall()
    return [c[0] for c in cur]

def getIdiomas(bd='./Bibliotheca.db'):
    with sqlite3.connect(bd) as conn:
        cur = conn.execute("SELECT DISTINCT idioma from Livros ORDER BY idioma ASC").fetchall()
    return [c[0] for c in cur if c[0].strip() != '']

 #Ordena a lista por title - se não houver lhe atribui ptbr e torna este vazio
def ordenaLivros(lst:list[tuple[str]]):
    l = [(id, str(title) or str(ptbr), '' if not title else str(ptbr), obt, aut, cat) for id, title, ptbr, obt, aut, cat in lst]
    return sorted(l, key=lambda x: x[1])

def getLivrosByAutor(aut:str, bd:str='./Bibliotheca.db'):
    with sqlite3.connect(bd) as conn:
        cur = conn.execute("""SELECT Livros._id, titulo_original, titulo_pt_br, obtido,
                REPLACE(GROUP_CONCAT(DISTINCT Autores.nome), ',', ', ' ) AS autores,
                REPLACE(GROUP_CONCAT(DISTINCT Categorias.categoria), ',', ', ' ) AS categorias
                FROM Livros
                JOIN Livros_Autores ON Livros._id = Livros_Autores.livro_id
                LEFT JOIN Autores ON Autores._id = Livros_Autores.autor_id
                LEFT JOIN Livros_Categorias ON Livros._id = Livros_Categorias.livro_id
                LEFT JOIN Categorias ON Categorias._id = Livros_Categorias.categoria_id
                WHERE Autores.nome LIKE ? GROUP BY Livros._id """, (aut,)).fetchall()
    return ordenaLivros(cur)
def getLivrosByTema(tem:str,bd:str='./Bibliotheca.db'):
    with sqlite3.connect(bd) as conn:
        cur = conn.execute("SELECT Livros._id, titulo_original, titulo_pt_br, obtido, " +
                "REPLACE(GROUP_CONCAT(DISTINCT Autores.nome), ',', ', ' ) AS autores, " +
                "REPLACE(GROUP_CONCAT(DISTINCT Categorias.categoria), ',', ', ' ) AS categorias " +
                "FROM Livros " +
                "JOIN Livros_Autores ON Livros._id = Livros_Autores.livro_id " +
                "LEFT JOIN Autores ON Autores._id = Livros_Autores.autor_id " +
                "LEFT JOIN Livros_Categorias ON Livros._id = Livros_Categorias.livro_id " +
                "LEFT JOIN Categorias ON Categorias._id = Livros_Categorias.categoria_id " +
                "LEFT JOIN Livros_Temas ON Livros._id = Livros_Temas.livro_id " +
                "LEFT JOIN Temas ON Temas._id = Livros_Temas.tema_id " +
                "WHERE Temas.tema LIKE ? GROUP BY Livros._id ", (tem,)).fetchall()
        return ordenaLivros(cur)
def getLivrosByCategory(cat:str, bd:str='./Bibliotheca.db'):
    with sqlite3.connect(bd) as conn:
        cur = conn.execute("SELECT Livros._id, titulo_original, titulo_pt_br, obtido, " +
                "REPLACE(GROUP_CONCAT(DISTINCT Autores.nome), ',', ', ') AS autores, " +
                "REPLACE(GROUP_CONCAT(DISTINCT Categorias.categoria), ',', ', ') AS categorias " +
                "FROM Livros " +
                "LEFT JOIN Livros_Autores ON Livros._id = Livros_Autores.livro_id " +
                "LEFT JOIN Autores ON Autores._id = Livros_Autores.autor_id " +
                "LEFT JOIN Livros_Categorias ON Livros._id = Livros_Categorias.livro_id " +
                "LEFT JOIN Categorias ON Categorias._id = Livros_Categorias.categoria_id " +
                "WHERE Livros._id IN (SELECT Livros._id FROM Livros" +
                "   LEFT JOIN Livros_Categorias ON Livros._id = Livros_Categorias.livro_id" +
                "   LEFT JOIN Categorias ON Categorias._id = Livros_Categorias.categoria_id" +
                "   WHERE Categorias.categoria LIKE ? )" +
                "GROUP BY Livros._id", (cat,)).fetchall()
    return ordenaLivros(cur)

def getAutor(nome:str, bd:str='./Bibliotheca.db'):
    with sqlite3.connect(bd) as conn:
        cur = conn.execute("SELECT _id, nome, nascimento, morte, nacionalidade, biografia FROM Autores WHERE Autores.nome LIKE ? ",(nome,)).fetchone()
        return cur

def updateAutor(id:int, nome:str, nascimento:str, morte:str, nacionalidade:str, sobre:str, bd:str='./Bibliotheca.db'):
    with sqlite3.connect(bd) as conn:
            conn.execute("""UPDATE Autores SET nome = ?, nascimento = ?, morte = ?, nacionalidade = ?, biografia = ? 
                            WHERE _id = ? """,(nome,nascimento,morte,nacionalidade,sobre,id))

def updateLivro(livroID: int, title: str, ptbr: str, idi: str, ano: int, edi: str, des: str, obt: bool, aut: list, cat: list, tem: list, bd: str = './Bibliotheca.db'):
    with sqlite3.connect(bd) as conn:
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")  # Garante que as FOREIGN KEYs estejam ativas

        cursor.execute("""UPDATE Livros SET titulo_original = ?, titulo_pt_br = ?,idioma = ?, ano_pub = ?,editora = ?,descricao = ?,obtido = ?
                WHERE _id = ?""", (title, ptbr, idi, ano, edi, des, obt, livroID))

        aut = [getID(cursor,"Autores", "nome", a) for a in aut]
        cat = [getID(cursor,"Categorias", "categoria", c) for c in cat]
        tem = [getID(cursor,"Temas", "tema", t) for t in tem]

        cursor.execute("""DELETE FROM Livros_Autores WHERE livro_id = ? """, (livroID,))
        cursor.executemany("INSERT INTO Livros_Autores (livro_id, autor_id) VALUES (?, ?)", [(livroID, autor_id) for autor_id in aut])

        cursor.execute("DELETE FROM Livros_Temas WHERE livro_id = ?", (livroID,))
        cursor.executemany("INSERT INTO Livros_Temas (livro_id, tema_id) VALUES (?, ?)", [(livroID, tema_id) for tema_id in tem])

        cursor.execute("DELETE FROM Livros_Categorias WHERE livro_id = ?", (livroID,))
        cursor.executemany("INSERT INTO Livros_Categorias (livro_id, categoria_id) VALUES (?, ?)", [(livroID, categoria_id) for categoria_id in cat])

def getLivro(id:int, bd:str='./Bibliotheca.db'):
    with sqlite3.connect(bd) as conn:
        cursor = conn.execute("""
            SELECT titulo_original, titulo_pt_br, idioma, ano_pub, editora, descricao, obtido,
                (SELECT GROUP_CONCAT(nome, '|') FROM 
                    (SELECT DISTINCT Autores.nome AS nome
                     FROM Livros_Autores JOIN Autores ON Autores._id = Livros_Autores.autor_id
                     WHERE Livros_Autores.livro_id = Livros._id)
                ) AS autores,
                (SELECT GROUP_CONCAT(categoria, '|')FROM 
                    ( SELECT DISTINCT Categorias.categoria AS categoria FROM Livros_Categorias
                    JOIN Categorias ON Categorias._id = Livros_Categorias.categoria_id WHERE Livros_Categorias.livro_id = Livros._id)
                ) AS categorias,
                (SELECT GROUP_CONCAT(tema, '|')FROM 
                    (SELECT DISTINCT Temas.tema AS tema FROM Livros_Temas
                    JOIN Temas ON Temas._id = Livros_Temas.tema_id WHERE Livros_Temas.livro_id = Livros._id)
                ) AS temas
                FROM Livros WHERE Livros._id = ? """, (id,)).fetchone()
        return [c.split('|') if isinstance(c, str) and '|' in c else c for c in cursor]