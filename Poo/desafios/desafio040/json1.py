import json
from usuario import Usuario
from aluno import Aluno


class JSON:
    def exportar(self,dados):
        json_resultado = json.dumps(
            dados,
            default=lambda o: o.__dict__,
            ensure_ascii=False,  # Mantém acentos legíveis
            indent=2
        )
        print(json_resultado)