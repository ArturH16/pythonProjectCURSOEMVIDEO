import sqlite3
from datetime import datetime

busca = input("Quem você está procurando?").strip()

try:
    with sqlite3.connect("meubanco1.db") as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute("SELECT nome,nascimento FROM amigos WHERE nome LIKE ?",(f"%{busca}%",))
        total = 0
        amigos = cur.fetchone()
        if amigos is None:
            print("Nenhum resultado foi encontrado")
        else:
            while amigos is not None:
                total += 1
                if not amigos["nascimento"]:
                    print(f"Amigo {amigos['nome']} não possui data de nascimento")
                else:
                    try:
                        data = datetime.strptime(str(amigos["nascimento"]).strip(), "%Y-%m-%d")
                    except ValueError:
                        print(f"Meu amigo {amigos['nome']} tem uma data incompleta ou inválida")
                    else:
                        dataAmigo = datetime.strptime(str(amigos["nascimento"]), "%Y-%m-%d")
                        print(f"Meu amigo {amigos["nome"]} nasceu em {dataAmigo.day}/{dataAmigo.month}/{dataAmigo.year}")
                amigos = cur.fetchone()
            print(f"Ao todo encontrei {total} amigos com o nome '{busca}'")

except sqlite3.Error as e:
    print(f"Erro durante a conexão com o banco de dados {banco}: {e}")
except Exception as e:
    print(f"Algo deu errado: {e}")