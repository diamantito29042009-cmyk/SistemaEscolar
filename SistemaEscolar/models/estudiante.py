from dataclasses import dataclass, field
from models.calificacion import Calificacion


@dataclass
class Estudiante:
    id: int
    nombre: str
    apellido: str
    grado: str
    seccion: str
    calificaciones: list = field(default_factory=list)

    @property
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "grado": self.grado,
            "seccion": self.seccion,
            "calificaciones": [
                calificacion.to_dict()
                for calificacion in self.calificaciones
            ]
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            nombre=data["nombre"],
            apellido=data["apellido"],
            grado=data["grado"],
            seccion=data["seccion"],
            calificaciones=[
                Calificacion.from_dict(c)
                for c in data.get("calificaciones", [])
            ]
        )