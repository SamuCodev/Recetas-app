from database import obtener_conexion

def obtener_todos():
    with obtener_conexion() as conexion:
        filas_recetas = conexion.execute(
            "SELECT id, nombre FROM recetas ORDER BY id"
        ).fetchall()

        if not filas_recetas:
            return []

        filas_ingredientes = conexion.execute(
            "SELECT receta_id, nombre, cantidad FROM ingredientes ORDER BY id"
        ).fetchall()

        ingredientes_por_receta = {}
        for receta_id, nombre, cantidad in filas_ingredientes:
            ingredientes_por_receta.setdefault(receta_id, []).append({
                "nombre": nombre,
                "cantidad": cantidad
            })

        return [
            {
                "id": id_receta,
                "nombre": nombre,
                "ingredientes": ingredientes_por_receta.get(id_receta, [])
            }
            for id_receta, nombre in filas_recetas
        ]

def obtener_por_id(id_receta):
    with obtener_conexion() as conexion:
        receta = conexion.execute(
            "SELECT id, nombre FROM recetas WHERE id = %s",
            (id_receta,),
        ).fetchone()

        if receta is None:
            return None

        ingredientes = conexion.execute(
            "SELECT nombre, cantidad FROM ingredientes WHERE receta_id = %s ORDER BY id",
            (id_receta,),
        ).fetchall()

        return {
            "id": receta[0],
            "nombre": receta[1],
            "ingredientes": [
                {"nombre": nombre, "cantidad": cantidad}
                for nombre, cantidad in ingredientes
            ]
        }

def crear_receta(receta):
    with obtener_conexion() as conexion:
        fila = conexion.execute(
            "INSERT INTO recetas (nombre) VALUES (%s) RETURNING id",
            (receta.nombre,),
        ).fetchone()

        id_receta = fila[0]

        for ingrediente in receta.ingredientes:
            conexion.execute(
                "INSERT INTO ingredientes (nombre, cantidad, receta_id) VALUES (%s, %s, %s)",
                (ingrediente.nombre, ingrediente.cantidad, id_receta),
            )

    return {
        "id": id_receta,
        "nombre": receta.nombre,
        "ingredientes": receta.ingredientes,
    }

def actualizar_receta(id_receta, receta):
    with obtener_conexion() as conexion:
        receta_updt = conexion.execute(
            "UPDATE recetas SET nombre = %s WHERE id = %s RETURNING id",
            (receta.nombre, id_receta)
        ).fetchone()

        if receta_updt is None:
            return None

        ingredientes = conexion.execute(
            "DELETE FROM ingredientes WHERE receta_id = %s",
            (id_receta,)
        )

        for ingrediente in receta.ingredientes:
            conexion.execute(
                "INSERT INTO ingredientes (nombre, cantidad, receta_id) VALUES (%s, %s, %s)",
                (ingrediente.nombre, ingrediente.cantidad, id_receta),
            )

    return{
        "id": id_receta,
        "nombre": receta.nombre,
        "ingredientes": receta.ingredientes
    }

def borrar_receta(id_receta):
    with obtener_conexion() as conexion:
        ingredientes_del = conexion.execute(
            "DELETE FROM ingredientes WHERE receta_id = %s RETURNING nombre, cantidad",
            (id_receta,),
        ).fetchall()

        receta_del = conexion.execute(
            "DELETE FROM recetas WHERE id = %s RETURNING nombre",
            (id_receta,),
        ).fetchone()

        if receta_del is None:
            return None       

    return{
        "id": id_receta,
        "nombre": receta_del[0],
        "ingredientes": [
            {"nombre": nombre, "cantidad": cantidad}
            for nombre, cantidad in ingredientes_del
        ],
    }