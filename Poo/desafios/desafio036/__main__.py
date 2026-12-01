from pagamento import finalizar_compra
from boleto import Boleto
from pix import PIX
from credito import CartaoCredito

def main():
    finalizar_compra(Boleto(),8500)

if __name__ == "__main__":
    main()