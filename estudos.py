import sqlite3


connector = sqlite3.connect('estudos.db')
cursor = connector.cursor()


#Verifica se a tabela ja existe, se nao, cria, se sim, ignora o comando
cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas(
        ID INTEGER Primary key AUTOINCREMENT,
        valor_vendas REAL NOT NULL,
        cliente_id INTEGER NOT NULL
    )
""")

# cursor.execute("""
#         INSERT INTO vendas (valor_vendas, cliente_id) values (50.25, 1)
# """)

connector.commit()

# cursor.execute("""
#         SELECT valor_vendas FROM vendas

# """)


cursor.execute("""
    SELECT valor_vendas FROM vendas WHERE cliente_id = 1

""")

result = cursor.fetchall()

print(result)

# for i, item in enumerate(result):
#     print(f"{i+1} - {item}")


