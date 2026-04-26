import sqlite3
conexao = sqlite3.connect("Meu_banco.db")
cursor = conexao.cursor()

#criando uma tabela 
cursor.execute("""CREATE TABLE IF NOT EXISTS pessoas
               (id INTEGER PRIMARY KEY, nome TEXT, idade INTERGER)""")
# inserindo alguns registros 
cursor.execute('INSERT INTO pessoas (nome, idade) VALUES ("Bob",25)')
cursor.execute('INSERT INTO pessoas (nome, idade) VALUES ("Alice",30)')
cursor.execute('INSERT INTO pessoas (nome, idade) VALUES ("Daniel",26)')

# confirmação de alteração 
conexao.commit()

# consultado os registros 
cursor.execute("SELECT * FROM pessoas")
for row in cursor.fetchall():
    print(row)
# fecrando conexão 
conexao.close()