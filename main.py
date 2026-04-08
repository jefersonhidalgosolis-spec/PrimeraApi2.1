from fastapi import FastAPI, HTTPException
from repository import Producto
from service import ProductoService

app = FastAPI()
_service = ProductoService()

# 1. READ (Lectura)
@app.get("/productos")
def get_all():
    return _service.listar_productos()


# 1.1 READ (Lectura) 
@app.get("/productos/{p_id}")
def get(p_id: int):
    return _service.buscar_por_id(p_id)

# 2. CREATE (Creación)
@app.post("/productos", status_code=201)
def create(producto: Producto):
    return _service.crear_nuevo(producto)

# 3. UPDATE (Actualización)
@app.put("/productos/{p_id}")
def update(p_id: int, producto: Producto):
    res = _service.actualizar_producto(p_id, producto)
    if not res:
        raise HTTPException(status_code=404, detail="No se encontró para actualizar")
    return res

# 4. DELETE (Eliminación)
@app.delete("/productos/{p_id}")
def delete(p_id: int):
    if _service.borrar(p_id):
        return {"mensaje": "Eliminado correctamente"}
    raise HTTPException(status_code=404, detail="ID no existente") 


