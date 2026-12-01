from funcionario import Funcionario

class Desenvolvedor(Funcionario):
    def __init__(self,nome,salario):
        super().__init__(nome,salario)

    def __str__(self) -> str:
        return f"{self.nome} ganha R${self.salario:,.2f} e por ser {self.__class__.__name__} o bônus será de R${self.calcular_bonus()}"

    def calcular_bonus(self):
        bonus = 0.10
        return bonus * self.salario
