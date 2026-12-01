from arquivo import abrir_arquivo
from pdf import PDF
from doc import DOC

def main():
    a1 = DOC("prova",250000)
    a2 = PDF("contrato",1300234)

    abrir_arquivo(a2)
    print(a2.nome_completo)


if __name__ == "__main__":
    main()