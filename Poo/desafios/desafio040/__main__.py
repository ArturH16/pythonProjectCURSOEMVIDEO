from aluno import Aluno
from usuario import Usuario
from exportar_dados import exportar_dados
from xml1 import XML
from json1 import JSON
def main():
    u = [
        Usuario("Mateus","mateus@gmail.com"),
        Usuario("Student","student@gmail.com")
    ]
    a = [
        Aluno("Artur","INFO","P5",),
        Aluno("Trovão","QUÍM","P0")
    ]
    exportar_dados(JSON(),u)
    #exportar_dados(XML(),a)


if __name__ == "__main__":
    main()
