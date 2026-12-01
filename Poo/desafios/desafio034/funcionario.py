from abc import ABC,abstractmethod

class Funcionario(ABC):
    def __init__(self,nome,salario:float):
        self.nome = nome
        self.__salario = 0
        self.salario = salario

    @property
    def salario(self):
        return self.__salario

    @salario.setter
    def salario(self,valor):
        if valor < self.__salario:
            raise ValueError("Você não pode reduzir o salário de um funcionário")
        else:
            self.__salario = valor

    @abstractmethod
    def calcular_bonus(self):
        pass