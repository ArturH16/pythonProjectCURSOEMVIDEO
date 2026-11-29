from aluno import Aluno
from rich import print,inspect
def main():
    a1 = Aluno("Maria",2000,"ADS")
    a1.add_curso("MODA")
    a1.curso = "MODA"
    a1.add_curso("ADS")
    a1.nascimento = 2010
    print(a1.idade)
    print(a1.__dict__)
if __name__ == "__main__":
    main()