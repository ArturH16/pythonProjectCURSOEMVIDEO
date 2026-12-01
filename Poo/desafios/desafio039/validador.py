from abc import ABC,abstractmethod

class Validador(ABC):
    @abstractmethod
    def validar(self,dado):
        pass

def validar_dado(validador:Validador,valor):
    try:
        res = validador.validar(valor)
        print(f"Valor: {valor} é válido? {res}")
    except:
        raise ValueError("Falha de verificação interna.")