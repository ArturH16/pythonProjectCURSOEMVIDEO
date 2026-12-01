from validador import validar_dado
from usuario import Usuario
from email1 import Email
from senha import Senha

def main():
    validar_dado(Usuario(),"gUs1234")
    validar_dado(Email(),"xppo@gmail.com")
    validar_dado(Senha(),"Testando#1")

if __name__ == "__main__":
    main()