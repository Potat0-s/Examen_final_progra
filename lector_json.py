import json

class LectorJSON:
    def __init__(self, archivo):
        self.__archivo = archivo
        self.__estudiantes = self.__leer_json()

    def __leer_json(self):
        try:
            with open(self.__archivo, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('estudiantes', [])
        except Exception as e:
            raise ValueError(f"Error al leer el archivo JSON: {e}")

    def mostrar_estudiantes(self):
        for est in self.__estudiantes:
            print(est)

    def filtrar_por_nombre(self, nombre):
        for est in self.__estudiantes:
            if nombre.strip().lower() in est['nombre'].strip().lower():
                return est
        return None
