from abc import ABC,abstractmethod

class Animal(ABC):
    def __init__(self,nome=""):
        self.nome = nome

    @abstractmethod
    def emitir_som(self):
        pass

class Pato(Animal):
    def emitir_som(self):
        print(f"QUACK QUACK")

class Cachorro(Animal):
    def emitir_som(self):
        print(f"!{self.nome} acabou de dizer AU AUAU")


class Spitz(Cachorro):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer au au au au au a ua auau  uaau")

class Pitbull(Cachorro):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer RUF RUF")


class Gato(Animal):
    def emitir_som(self):
        print(f"{self.nome} MIAU MIAU")

class Galinha(Animal):
    def emitir_som(self):
        print("POPOPO")