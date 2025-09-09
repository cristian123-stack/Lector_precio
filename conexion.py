import pymysql

class Conexion:
    connection = None

    def __init__(self):
        pass

    @classmethod
    def getConnection(cls):
        if cls.connection is None:
            try:
                cls.connection = pymysql.connect(
                    host='localhost',
                    port=3306,
                    user='',
                    password='',
                    db='',
                    cursorclass=pymysql.cursors.DictCursor  # Devuelve resultados como diccionarios
                )
                print("Conexión exitosa a la base de datos.")
            except pymysql.MySQLError as e:
                print(f"Error al conectar a la base de datos: {e}")
                cls.connection = None
        return cls.connection

    @classmethod
    def closeConnection(cls):
        try:
            if cls.connection is not None:
                if cls.connection.open:
                    cls.connection.close()
                    print('Se cerró con éxito la conexión.')
                else:
                    print('La conexión no está abierta.')
            else:
                print('No hay ninguna conexión establecida.')
        except pymysql.MySQLError as e:
            print(f'Error al cerrar la conexión: {e}')
        finally:
            cls.connection = None
