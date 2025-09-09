from producto import Producto
from conexion import Conexion

class ProductoDao:
    def __init__(self):
        self.conn = Conexion.getConnection()

    def buscar_producto(self, codigo_barra: str) -> Producto | None:
        """Busca un producto por su código de barra"""
        try:
            with self.conn.cursor() as cursor:
                cursor.execute("SELECT * FROM Producto WHERE id=%s", (codigo_barra,))
                row = cursor.fetchone()
                if row:
                    p = Producto()
                    p.id = row["id"]
                    p.nombre = row["nombre"]
                    p.precio = row["precio"]
                    p.descripcion = row["descripcion"]
                    return p
        except Exception as e:
            print(f"Error al buscar producto: {e}")
        return None

    def existe_producto(self, codigo_barra: str) -> bool:
        """Verifica si un producto existe en la base de datos"""
        try:
            with self.conn.cursor() as cursor:
                cursor.execute("SELECT COUNT(*) as count FROM Producto WHERE id=%s", (codigo_barra,))
                row = cursor.fetchone()
                return row["count"] > 0
        except Exception as e:
            print(f"Error al verificar producto: {e}")
            return False

    def agregar_producto(self, producto: Producto) -> bool:
        """Agrega un nuevo producto"""
        try:
            with self.conn.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Producto (id, nombre, precio, descripcion) VALUES (%s, %s, %s, %s)",
                    (producto.id, producto.nombre, producto.precio, producto.descripcion)
                )
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error al agregar producto: {e}")
            return False

    def actualizar_producto(self, producto: Producto) -> bool:
        """Actualiza un producto existente"""
        try:
            with self.conn.cursor() as cursor:
                cursor.execute(
                    "UPDATE Producto SET nombre=%s, precio=%s, descripcion=%s WHERE id=%s",
                    (producto.nombre, producto.precio, producto.descripcion, producto.id)
                )
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error al actualizar producto: {e}")
            return False

    def eliminar_producto(self, codigo_barra: str) -> bool:
        """Elimina un producto por código de barra"""
        try:
            with self.conn.cursor() as cursor:
                cursor.execute("DELETE FROM Producto WHERE id=%s", (codigo_barra,))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error al eliminar producto: {e}")
            return False
