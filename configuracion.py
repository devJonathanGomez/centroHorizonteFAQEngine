"""Lectura de la configuración local del procesador."""

import json


def cargar_configuracion(ruta):
    """Lee el JSON, comprueba las opciones y completa el tamaño por defecto."""
    with ruta.open(encoding="utf-8") as archivo:
        configuracion = json.load(archivo)

    if not isinstance(configuracion, dict):
        raise ValueError(f"{ruta} debe contener un objeto JSON")

    for clave in ("webhook_url", "inbox_dir", "state_file"):
        valor = configuracion.get(clave)
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"{ruta} requiere '{clave}' como texto no vacío")

    cantidad = configuracion.setdefault("batch_size", 5)
    if type(cantidad) is not int or cantidad < 1:
        raise ValueError(f"{ruta} requiere 'batch_size' como entero positivo")

    return configuracion
