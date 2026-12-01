from abc import ABC,abstractmethod

class Arquivo(ABC):
    def __init__(self,nome,tamanho):
        self.nome = nome
        self._extensao = ""
        self.tamanho = round((tamanho / 1024),1)

    @property
    def nome_completo(self):
        nome_completo = self.nome + self._extensao + "(" + str(self.tamanho) + "MB)"
        return f"'{nome_completo}'"

    @abstractmethod
    def abrir(self):
        pass

def abrir_arquivo(objeto):
    try:
        objeto.abrir()
        return True
    except Exception as e:
        print(f"Houve um problema na abertura do {objeto.__class__.__name__}: {e}")