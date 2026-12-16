from typing import Annotated
from pydantic import BaseModel, Field, StringConstraints

textoConContenido = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1)
]


class Ingrediente(BaseModel):
    nombre: textoConContenido
    cantidad: textoConContenido

class recetaCreate(BaseModel):
    nombre: textoConContenido
    ingredientes: list[Ingrediente] = Field(min_length=1)

class recetaResponse(recetaCreate):
    id: int
    ingredientes: list[Ingrediente]