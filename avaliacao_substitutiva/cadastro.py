import psycopg2

# Estabelece conexao com o PostgreSQL
conn = psycopg2.connect(
    host="db",
    database="escola",
    user="postgres",
    password="password"
)
cur = conn.cursor()

# Cria a tabela alunos
cur.execute("""
    CREATE TABLE IF NOT EXISTS alunos (
        id SERIAL PRIMARY KEY,
        nome VARCHAR(100),
        ra VARCHAR(15),
        telefone VARCHAR(20),
        endereco VARCHAR(200)
    )
""")

# Insere cinco registros na tabela
als = [
    ("Ana Souza", "1001", "43999990001", "Rua A, 100"),
    ("Bruno Lima", "1002", "43999990002", "Rua B, 200"),
    ("Carla Dias", "1003", "43999990003", "Rua C, 300"),
    ("Diego Reis", "1004", "43999990004", "Rua D, 400"),
    ("Elena Melo", "1005", "43999990005", "Rua E, 500")
]

cur.executemany("""
    INSERT INTO alunos (nome, ra, telefone, endereco)
    VALUES (%s, %s, %s, %s)
""", als)

conn.commit()
print("Dados inseridos com sucesso.")

# Encerra a conexao com o banco
cur.close()
conn.close()
