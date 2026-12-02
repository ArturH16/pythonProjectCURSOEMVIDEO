from xml1 import XML
from json1 import JSON

def exportar_dados(formato:XML|JSON,dados:list):
    if isinstance(formato,XML):
        formato.exportar(dados)
    elif isinstance(formato,JSON):
        formato.exportar(dados)
    else:
        raise ValueError("Erro interno.")
