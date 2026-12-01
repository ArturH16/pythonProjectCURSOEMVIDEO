from pagamento import Pagamento


class CartaoCredito(Pagamento):
    def __init__(self):
        super().__init__()

    def pagar(self):
        print(f"Pagamento CONFIRMADO de {self.fvalor} via Cartão de Crédito")