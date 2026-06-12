from dataclasses import dataclass

@dataclass
class Calificacion:
    materia: str
    nota: float

    def to_dict(self):
        return {
            "materia": self.materia,
            "nota": self.nota
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            materia=data["materia"],
            nota=data["nota"]
        )               