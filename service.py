from repository import ProductoRepository, Producto

class ProductoService:
    def __init__(self):
        self.repo = ProductoRepository()

    def listar_productos(self): #get
        return self.repo.obtener_todos()

    def buscar_por_id(self, p_id: int): #get
        return self.repo.obtener_por_id(p_id)

    def crear_nuevo(self, producto: Producto): #post
        return self.repo.guardar(producto)

    def actualizar_producto(self, p_id: int, datos: Producto): #put
        return self.repo.actualizar(p_id, datos)

    def borrar(self, p_id: int): #delete 
        return self.repo.eliminar(p_id)