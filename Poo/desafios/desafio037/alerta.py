from rich import print
from rich.panel import Panel
from mensagem import Mensagem

class Alerta(Mensagem):
    def __init__(self,texto):
        super().__init__(texto)
        self._icone = ":warning:"

    def mostrar(self):
        renderable = self._mensagem
        title = f"{self._icone} [b]ALERTA[/] {self._icone}"
        caixa = Panel(f"[b]{renderable}[/]", title=title, style="black on yellow")
        print(caixa)