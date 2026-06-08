import sqlite3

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
    #coloca os dados na tabela
    #values sao placeholders, protegem os dados contra ataques de SQL injection
    cursor.execute("""
        INSERT INTO historico (heroi, resultado) VALUES (?, ?)
    """, (heroi, resultado))
    conexao.commit()
    conexao.close()
    print(f"Olá {heroi}, sua partida foi salva com sucesso!")

#obter o historico
def listar_partidas():
    conexao = obter_conexao()
    cursor = conexao.cursor()
    #seleciona tudo da tabela historico
    cursor.execute("SELECT * FROM historico ORDER BY data DESC")
    partidas = cursor.fetchall() #pega os resultados encontrados
    conexao.close()
    print("\n=== HISTÓRICO DE PARTIDAS ===")
    #mostra cada linha
    for linha in partidas:
        print(f"ID: {linha[0]} | Herói: {linha[1]} | Resultado: {linha[2]} | Data: {linha[3]}")
        print("-" * 40)
