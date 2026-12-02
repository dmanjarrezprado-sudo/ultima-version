# cache.py
# Este archivo guarda resultados en memoria para no repetir una búsqueda.
# Se usa desde api.py. Los datos se borran cuando se cierra el programa.

# Diccionario donde se guardan los resultados.
datos = {}


def get(clave):
    # Busca una clave. Si no existe, devuelve None.
    return datos.get(clave)


def set(clave, valor):
    # Guarda el resultado usando una clave.
    datos[clave] = valor


def clear():
    # Borra todos los resultados guardados.
    datos.clear()


def info():
    # Devuelve cuántos resultados hay guardados.
    return {"entradas": len(datos)}
