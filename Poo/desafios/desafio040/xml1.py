import xml.etree.ElementTree as xml1
from usuario import Usuario
from aluno import Aluno


class XML:

    def exportar(self,dados:list):
        root = xml1.Element("dados")
        if isinstance(dados[0],Usuario):
            for u in dados:
                usuario = xml1.SubElement(root,"usuario")
                xml1.SubElement(usuario,"nome").text = u.nome
                xml1.SubElement(usuario,"email").text = u.email
            xml1.indent(root,space= "        ")
            print(xml1.tostring(root,encoding="unicode"))
        elif isinstance(dados[0],Aluno):
            for a in dados:
                aluno = xml1.SubElement(root,"aluno")
                xml1.SubElement(aluno,"nome").text = a.nome
                xml1.SubElement(aluno,"curso").text = a.curso
                xml1.SubElement(aluno,"serie").text = a.serie
            xml1.indent(root,space="        ")
            print(xml1.tostring(root,encoding="unicode"))