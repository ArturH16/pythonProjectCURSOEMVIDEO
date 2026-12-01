from carrinho import Carrinho
from produto import Produto
def main():
    c1 = Carrinho()
    c2 = Carrinho()
    p1 = Produto("Mouse",325)
    p2 = Produto("Teclado",433)
    p3 = Produto("Memória 256",1800)
    p4 = Produto("Placa de Vídeo",25999)
    c1 = c1 + p1 + p3 + p4
    c2 = c2 + c1 + p2
    print(c2)

if __name__ == "__main__":
    main()