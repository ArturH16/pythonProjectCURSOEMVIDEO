from pagamento import Pagamento


class PIX(Pagamento):
    def __init__(self):
        super().__init__()

    def pagar(self):
        print(f"Pagamento CONFIRMADO de {self.fvalor} via PIX")