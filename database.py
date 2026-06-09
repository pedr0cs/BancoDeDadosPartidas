import sqlite3
from datetime import datetime

_FORMATOS_DATA = (
    "%d/%m/%Y %H:%M",
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d %H:%M",
)


def _parse_data_partida(data_str):
    if not data_str:
        return datetime.min
    for formato in _FORMATOS_DATA:
        try:
            return datetime.strptime(data_str, formato)
        except ValueError:
            continue
    return datetime.min


def obter_conexao():
    conexao = sqlite3.connect("partidas.db")
    return conexao

def criar_tabela():
    conexao = obter_conexao()
    cursor = conexao.cursor()
    #cria a tabela "historico" se ela não existir
    #cria uma coluna de id
    #coluna pra personagem
    #resultado da partida
    #dia e horario
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historico (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        heroi TEXT NOT NULL,
        resultado TEXT NOT NULL,
        data TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
    """)
    conexao.commit()
    conexao.close()

#salvar a partida
def salvar_partida(heroi, resultado):
    conexao = obter_conexao()
    cursor = conexao.cursor()
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")
    #coloca os dados na tabela
    #values sao placeholders, protegem os dados contra ataques de SQL injection
    cursor.execute("""
        INSERT INTO historico (heroi, resultado, data) VALUES (?, ?, ?)
    """, (heroi, resultado, data_atual))
    conexao.commit()    
    conexao.close()
    print(f"Olá {heroi}, sua partida foi salva com sucesso!")

#obter o historico
def listar_partidas():
    conexao = obter_conexao()
    cursor = conexao.cursor()
    #seleciona tudo da tabela historico
    cursor.execute("SELECT * FROM historico")
    partidas = cursor.fetchall()
    partidas.sort(
        key=lambda p: (_parse_data_partida(p[3]), p[0]),
        reverse=True,
    )
    conexao.close()
    print("\n=== HISTÓRICO DE PARTIDAS ===")
    #mostra cada linha
    for linha in partidas:
        print(f"Herói: {linha[1]} | Resultado: {linha[2]} | Data: {linha[3]}")
        print("-" * 40)
    return partidas
