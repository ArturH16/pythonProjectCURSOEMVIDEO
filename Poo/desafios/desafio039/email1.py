from validador import Validador
import re
class Email(Validador):
    def validar(self,dado:str):
        padrao = r"[a-z0-9_.]+@[a-z0-9_]+(\.[a-z0-9_]+)*\.[a-zA-Z]{2,}"
        if not re.fullmatch(padrao, dado):
            return False

        return True
