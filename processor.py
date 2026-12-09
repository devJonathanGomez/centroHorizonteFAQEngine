"""Punto de entrada para enviar consultas pendientes a n8n por lotes."""

import json
from pathlib import Path

from configuracion import cargar_configuracion
from consultas import formar_lotes, leer_consulta, listar_archivos_consultas
from estado import cargar_o_crear_estado, es_pendiente
from http_client import call_n8n


RUTA_CONFIGURACION = Path(__file__).resolve().with_name("config.json")


def main(ruta_configuracion=RUTA_CONFIGURACION):
    """Prepara los archivos pendientes, envía cada lote y muestra la respuesta."""
    configuracion = cargar_configuracion(ruta_configuracion)
    carpeta_proyecto = ruta_configuracion.parent
    estado = cargar_o_crear_estado(carpeta_proyecto / configuracion["state_file"])
    archivos = listar_archivos_consultas(carpeta_proyecto / configuracion["inbox_dir"])
    pendientes = [ruta for ruta in archivos if es_pendiente(estado, ruta.stem)]

    for lote in formar_lotes(pendientes, configuracion["batch_size"]):
        consultas = [leer_consulta(ruta) for ruta in lote]
        respuesta = call_n8n(configuracion["webhook_url"], {"queries": consultas})

        # Aquí se integra la validación y el guardado de las respuestas del lote.
        print(json.dumps(respuesta, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
