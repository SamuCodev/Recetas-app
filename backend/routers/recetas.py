from fastapi import APIRouter, HTTPException
from database import obtener_conexion
from schemas import recetaCreate, recetaResponse
from repositories.recetas import obtener_todos, obtener_por_id, crear_receta, actualizar_receta, borrar_receta

router = APIRouter()

@router.get("/recetas")
def obtener_recetas():
    recetas = obtener_todos()

    if not recetas:
        raise HTTPException(status_code=404, detail="No hay recetas")
    
    return recetas
    
@router.get("/recetas/{id_receta}")
def mostrar_receta_id(id_receta:int):
    receta = obtener_por_id(id_receta)

    if receta is None:
        raise HTTPException(status_code=404, detail="No se encontro la receta")

    return receta

@router.post("/recetas/create", response_model=recetaResponse)
def post_receta(receta: recetaCreate):
    receta_nueva = crear_receta(receta)
    return receta_nueva


@router.put("/recetas/{id_receta}", response_model=recetaResponse)
def put_receta(id_receta: int,receta: recetaCreate):
        receta_updt = actualizar_receta(id_receta, receta)

        if receta_updt is None:
            raise HTTPException(status_code=404, detail="No se encontro esa receta")

        return receta_updt

@router.delete("/recetas/{id_receta}", response_model=recetaResponse)
def eliminar_receta(id_receta: int):
    receta = borrar_receta(id_receta)

    if receta is None:
        raise HTTPException(status_code=404, detail="Receta no encontrada")

    return receta
    

