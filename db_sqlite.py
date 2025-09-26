import sqlite3
import pandas as pd

DB_FILE = 'dados.db'

def init_db():
    """Inicializa o banco SQLite e cria a tabela de cidades/estados/países."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS locais_geograficos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_cidade TEXT NOT NULL,
            estado TEXT NOT NULL,
            pais TEXT DEFAULT 'Brasil'
        )
    ''')
    conn.commit()
    conn.close()

def inserir_cidade(nome_cidade, estado, pais='Brasil'):
    """Insere uma nova cidade/estado no SQLite."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO locais_geograficos (nome_cidade, estado, pais)
        VALUES (?, ?, ?)
    ''', (nome_cidade, estado, pais))
    conn.commit()
    conn.close()
    return "Cidade inserida com sucesso!"

def listar_cidades():
    """Lista todas as cidades do SQLite como DataFrame."""
    conn = sqlite3.connect(DB_FILE)
    df = pd.read_sql_query("SELECT * FROM locais_geograficos", conn)
    conn.close()
    return df

def buscar_cidade_por_nome(nome_cidade):
    """Busca uma cidade específica no SQLite."""
    conn = sqlite3.connect(DB_FILE)
    df = pd.read_sql_query(
        "SELECT * FROM locais_geograficos WHERE nome_cidade LIKE ?",
        conn, params=(f"%{nome_cidade}%",)
    )
    conn.close()
    return df

# Inicializa o DB com dados de exemplo
init_db()
# Limpa a tabela e insere novos dados de exemplo
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()
cursor.execute("DELETE FROM locais_geograficos")
conn.commit()
conn.close()

inserir_cidade("João Pessoa", "Paraíba")
inserir_cidade("Recife", "Pernambuco")
inserir_cidade("Natal", "Rio Grande do Norte")
inserir_cidade("Fortaleza", "Ceará")
inserir_cidade("Salvador", "Bahia")