import sqlite3

busca = input("Quem você está procurando?").strip()

try:
    with sqlite3.connect("meubanco1.db") as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute("SELECT * FROM amigos WHERE nome LIKE ?",(f"%{busca}%",))

        for (total,amigos) in enumerate(cur,start=1):
            print(f"Meu amigo {amigos["nome"]} nasceu em {amigos[2]} ")

        print(f"Ao todo encontrei {total} amigos com o nome '{busca}'")
except sqlite3.Error as e:
    print(f"Erro durante a conexão com o banco de dados {banco}: {e}")
except Exception as e:
    print(f"Algo deu errado: {e}")
