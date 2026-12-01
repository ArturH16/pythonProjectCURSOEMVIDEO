from gerente import Gerente
from designer import Designer
from desenvolvedor import Desenvolvedor

def main():
    f = Desenvolvedor("Pedro",1800)
    f.salario =1000
    print(f)


if __name__ == "__main__":
    main()