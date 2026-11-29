from abc import ABC
from datetime import date

class Pessoa(ABC):
    def __init__(self,nome,nasc):
        self._nome = nome
        self._nascimento = None
        self.nascimento = nasc
    @property
    def nascimento(self):
        return self._nascimento
    @nascimento.setter
    def nascimento(self,ano_novo):
        if ano_novo >  date.today().year or ano_novo < 1900:
            raise ValueError(f"Ano {ano_novo} é inválido")
        else:
            self._nascimento = ano_novo
    @property
    def idade(self):
        idade = date.today().year - self._nascimento
        return  idade
    @idade.setter
    def idade(self,novaIdade):
        raise PermissionError("Você não pode alterar a idade. Mude o ano de nascimento.")