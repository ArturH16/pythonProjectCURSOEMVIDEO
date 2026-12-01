from validador import Validador
import re
class Senha(Validador):
    def validar(self,dado:str):
        if len(dado) < 8:
            return False
        elif not bool(re.search(r"[A-Z]", dado)):
            return False
        elif not  bool(re.search(r"[@#$_]", dado)):
            return False

        return True
