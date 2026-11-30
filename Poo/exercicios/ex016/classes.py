class Numero:
    def __init__(self,valor):
        self.valor = valor

    def dobrar(self):
        self.valor *= 2

    def __str__(self) -> str:
        return f"Tenho o valor {self.valor} dentro do {self.__class__.__name__}"


class Texto:
    def __init__(self, txt):
        self.txt = txt

    def dobrar(self):
        self.txt = self.txt + " " +  self.txt

    def __str__(self) -> str:
        return f"Tenho o valor '{self.txt}' dentro do {self.__class__.__name__}"


class Lista:
    def __init__(self, lst:list=[]):
        self.valores = lst

    def dobrar(self):
        self.valores = self.valores + self.valores

    def __str__(self) -> str:
        return f"Tenho a lista {self.valores} dentro do {self.__class__.__name__}"


class Papel:
    def __init__(self):
        self.dobrado = False

    def dobrar(self):
        self.dobrado = True

    def __str__(self) -> str:
        return f"Papel dobrado? {self.dobrado}"


class Casa:
    def __str__(self) -> str:
        return f"ERa uma casa, muito engraçada..."


def tente_dobrar(objeto):
    try:
        objeto.dobrar()
    except:
        print(f"Tive dificuldade em dobrar o objeto {objeto.__class__.__name__}")

