from validador import Validador
import re
class Usuario(Validador):
    def validar(self,dado:str):
        padrao = r"[a-záàâãéèêíïóôõöúç0-9_]{5,20}"

        if not re.fullmatch(padrao, dado):
            return False

        return True
