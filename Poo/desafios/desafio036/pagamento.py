from abc import ABC,abstractmethod

class Pagamento(ABC):
    def __init__(self):
        self._valor = 0
        
    @property
    def fvalor(self):
        return f"R${self._valor:,.2f}"

    @abstractmethod
    def pagar(self):
        pass

def finalizar_compra(tipo_pag,valor):
    try:
        tipo_pag._valor = valor
        tipo_pag.pagar()
        return True
    except:
        raise ValueError("Pagamento não realizado. Verificar forma de pagamento.")