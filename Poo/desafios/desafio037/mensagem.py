from rich import print
from rich.panel import Panel
class Mensagem:
    def __init__(self,texto):
        self._mensagem = texto
        self._tipo = "mensagem"
        self._icone = ":speech_balloon:"

    def mostrar(self):
        renderable = self._mensagem
        title = f"{self._icone} [b]AVISO[/] {self._icone}"
        caixa = Panel(f"[b]{renderable}[/]",title=title,style="white on black")
        print(caixa)

