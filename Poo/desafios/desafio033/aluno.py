from pessoa import Pessoa

class Aluno(Pessoa):
    cursos_oficiais = ["ADM", "ADS", "ENG", "CONT"]
    def __init__(self,nome,nasc,curso):
        super().__init__(nome,nasc)
        self.curso = curso
    @property
    def curso(self):
        return self._curso
    @curso.setter
    def curso(self,curso):
        curso = curso.strip().upper()
        if curso not in self.cursos_oficiais:
            raise ValueError(f"O curso {curso} não está na lista de cursos oficiais.")
        else:
            self._curso = curso

    def add_curso(self,curso):
        curso = curso.strip().upper()
        if curso in Aluno.cursos_oficiais:
            raise ValueError(f"Curso {curso} já está na lista de cursos oficiais")
        else:
            self.cursos_oficiais.append(curso)