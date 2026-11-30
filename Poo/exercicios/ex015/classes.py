class Porta:
    def abrir(self):
        print("Gire maçaneta")

class Empresa:
    def abrir(self):
        print("Crie um CNPJ")

class Ovo:
    def abrir(self):
        print("Quebre a casca do ovo")


class Pedra:
    pass

def tentar_abrir(obj):
    try:
        obj.abrir()
    except:
        print(f"Não foi possível abrir com o objeto {obj.__class__.__name__}")