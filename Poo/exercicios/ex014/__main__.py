from classe import *

def main():
    c1 = Carteira(1000)
    c2 = Carteira(2000)

    if (c1 == c2):
        print("Vocês têm o mesmo valor na carteira")
    else:
        print("As carteiras têm valores diferentes")

    if (c1 < c2):
        print("A segunda carteira tem mais dinheiro")
    else:
        print("A primeira carteira tem mais dinheiro")

    print(c1)
    print(c2)


if __name__ == "__main__":
    main()