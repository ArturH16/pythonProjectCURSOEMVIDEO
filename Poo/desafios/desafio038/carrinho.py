from produto import Produto
class Carrinho:
    def __init__(self):
        self.produtos = []

    @property
    def total(self):
        total = 0
        for v in self.produtos:
            total += v.preco
        return total

    def __str__(self) -> str:
        mensagem = ""
        for p in self.produtos:
            mensagem += "-----------------------\n"
            mensagem += f"{p.nome} (R$ {p.preco:,.2f})\n"
        mensagem += "-----------------------\n"
        mensagem += f"Total: R${self.total:,.2f}"
        return mensagem

    def __add__(self, other:"Carrinho|Produto|list"):
        novo_carrinho = Carrinho()
        novo_carrinho.produtos = self.produtos.copy()
        if isinstance(other,Carrinho):
            for v in other.produtos:
                novo_carrinho.produtos.append(v)
        elif isinstance(other,Produto):
            novo_carrinho.produtos.append(other)
        else:
            raise TypeError("Incompatível com os objetos esperados")
        return novo_carrinho