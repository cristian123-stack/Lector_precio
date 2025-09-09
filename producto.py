class Producto:
    def __init__(self) -> None:
        self.__id = 0
        self.__nombre = ''
        self.__precio = 0
        self.__descripcion = ""

    @property
    def id(self):
        return self.__id
    
    @id.setter
    def id(self, valor):
        self.__id = valor

    @property
    def nombre(self):
        return self.__nombre
    
    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def precio(self):
        return self.__precio
    
    @precio.setter
    def precio(self, valor):
        self.__precio = valor

    @property
    def descripcion(self):
        return self.__descripcion
    
    @descripcion.setter
    def descripcion(self, valor):
        self.__descripcion = valor

    def __str__(self):
        return f'Producto: {self.nombre}, ID: {self.id}, Precio: {self.precio}, Descripción: {self.descripcion}'
