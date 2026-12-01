from arquivo import Arquivo

class PDF(Arquivo):
    def __init__(self,nome,tamanho):
        super().__init__(nome,tamanho)
        self._extensao = ".pdf"

    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no Adobe Reader")