from Modelo.conexion import Conexion

class MarcaModel:
    def __init__(self):
        self.db = Conexion.get_db()
        self.collection = self.db['marcas']

    def agregar_marca(self, nombre):
        if not self.collection.find_one({"nombre": nombre}):
            return self.collection.insert_one({"nombre": nombre})
        return None

    def obtener_marcas(self):
        return list(self.collection.find())

    def eliminar_marca(self, nombre):
        return self.collection.delete_one({"nombre": nombre})