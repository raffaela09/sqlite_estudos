import sqlite3 

#pra conectar com o banco de dados
connector = sqlite3.connect('database.db')
cursor = connector.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        valor_venda REAL NOT NULL,
        cliente_id INTEGER NOT NULL
    )
""")

#inserir dados 
# cursor.execute("""
#     insert into vendas values (15, 60, 1)
# """)

#fazer o commit dentro do banco de dados
connector.commit()


# connector.execute("""select * from vendas""")




#retorna todas as linhas restantes
vendas = cursor.fetchall()