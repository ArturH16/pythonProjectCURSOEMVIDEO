from arquivo import Arquivo

class DOC(Arquivo):
    def __init__(self,nome,tamanho):
        super().__init__(nome,tamanho)
        self._extensao = ".docx"

    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no Microsoft Word")