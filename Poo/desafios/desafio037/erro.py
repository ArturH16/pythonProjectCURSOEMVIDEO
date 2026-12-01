from rich import print
from rich.panel import Panel
from mensagem import Mensagem

class Erro(Mensagem):
    def __init__(self,texto):
        super().__init__(texto)
        self._icone = ":prohibited:"

    def mostrar(self):
        renderable = self._mensagem
        title = f"{self._icone} [b]ERRO[/] {self._icone}"
        caixa = Panel(f"[b]{renderable}[/]", title=title, style="yellow on red")
        print(caixa)
