from classes040 import *

def main():
    a = [Aluno("Artur","Informática","6 período"),
         Aluno("Soraia","Engenharia de Software","8 período")
         ]

    exportar_dados(JSON(),a)
    exportar_dados(XML(),a)
if __name__ == "__main__":
    main()