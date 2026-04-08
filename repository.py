from pydantic import BaseModel
from typing import Optional, List

class Producto(BaseModel):
    id: Optional[int] = None
    nombre: str
    precio: float

# DATA EN MEMORIA (Precargada)
db_memoria: List[Producto] = [
    Producto(id=1, nombre="Monitor 24'", precio=150.0),
    Producto(id=2, nombre="Mouse Gamer", precio=25.0)
]

class ProductoRepository:
    def obtener_todos(self):
        return db_memoria

    def obtener_por_id(self, p_id: int): 
        return next((p for p in db_memoria if p.id == p_id), None)

    def guardar(self, producto: Producto):
        producto.id = len(db_memoria) + 1
        db_memoria.append(producto)
        return producto

    def actualizar(self, p_id: int, producto_nuevo: Producto):
        for index, p in enumerate(db_memoria):
            if p.id == p_id:
                producto_nuevo.id = p_id
                db_memoria[index] = producto_nuevo
                return producto_nuevo
        return None

    def eliminar(self, p_id: int):
        global db_memoria
        producto = self.obtener_por_id(p_id)
        if producto:
            db_memoria.remove(producto)
            return True
        return False