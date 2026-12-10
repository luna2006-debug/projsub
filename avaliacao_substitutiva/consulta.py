import psycopg2

conn = psycopg2.connect(
    host="db",
    database="escola",
    user="postgres",
    password="password"
)
cur = conn.cursor()

cur.execute("SELECT id, nome, ra, telefone, endereco FROM alunos")
regs = cur.fetchall()

print("Todos os alunos cadastrados:")
for r in regs:
    print(r)

ra_busc = "1003"
cur.execute(
    "SELECT id, nome, ra, telefone, endereco FROM alunos WHERE ra = %s",
    (ra_busc,)
)
al_esp = cur.fetchone()

print("\nAluno consultado pelo RA:")
print(al_esp)

# Encerra a conexao com o banco
cur.close()
conn.close()
