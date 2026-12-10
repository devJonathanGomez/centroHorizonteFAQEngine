"""Estado inicial y selección de consultas pendientes."""

import json


def cargar_o_crear_estado(ruta):
    """Lee el estado existente o crea un JSON vacío si todavía no existe."""
    try:
        with ruta.open(encoding="utf-8") as archivo:
            estado = json.load(archivo)
    except FileNotFoundError:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        estado = {}
        with ruta.open("x", encoding="utf-8") as archivo:
            json.dump(estado, archivo)
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise ValueError(f"Estado inválido en {ruta}: {error}") from error

    if not isinstance(estado, dict):
        raise ValueError(f"El estado de {ruta} debe ser un objeto JSON")

    for identificador, registro in estado.items():
        if not isinstance(registro, dict) or registro.get("status") not in (
            "resolved", "needs_review", "error"
        ):
            raise ValueError(f"Estado inválido para '{identificador}' en {ruta}")

    return estado


def es_pendiente(estado, identificador):
    """Indica si la consulta es nueva o quedó en error."""
    if identificador not in estado:
        return True
    return estado[identificador]["status"] == "error"
