"""Punto de entrada: envía las consultas pendientes a n8n por lotes y guarda los resultados."""

import sys
from pathlib import Path

from .configuracion import cargar_configuracion
from .consultas import formar_lotes, leer_consulta, listar_archivos_consultas
from .errores import ErrorContrato, ErrorEstadoCorrupto
from .guardar_estado import GuardarEstado
from .http_client import WebhookError, call_n8n
from .validador import ValidadorContrato


RUTA_CONFIGURACION = Path(__file__).resolve().parent.parent / "config.json"


def preparar_lote(lote, guardar):
    """Lee los archivos del lote y devuelve las consultas que se pueden enviar.

    Una consulta vacía o ilegible se registra como error sin enviarla a n8n.
    """
    consultas = []
    for ruta in lote:
        try:
            consulta = leer_consulta(ruta)
        except (OSError, UnicodeDecodeError) as error:
            guardar.registrar_error(ruta.stem, f"No se pudo leer la consulta: {error}")
            continue
        if not consulta["question"].strip():
            guardar.registrar_error(consulta["id"], "La consulta está vacía")
            continue
        consultas.append(consulta)
    return consultas


def procesar_lote(consultas, configuracion, guardar, validador):
    """Envía un lote a n8n, valida la respuesta y registra el resultado de cada id."""
    ids = [consulta["id"] for consulta in consultas]
    try:
        respuesta = call_n8n(configuracion["webhook_url"], {"queries": consultas})
        resultados = validador.validar_lote(respuesta, ids)
    except WebhookError as error:
        for id_ in ids:
            guardar.registrar_error(id_, str(error))
        return
    except ErrorContrato as error:
        for id_ in ids:
            guardar.registrar_error(id_, str(error), ultima_respuesta=respuesta)
        return

    for id_, resultado in resultados.items():
        if isinstance(resultado, ErrorContrato):
            guardar.registrar_error(id_, str(resultado))
        else:
            guardar.registrar_resultado(id_, resultado)


def main(ruta_configuracion=RUTA_CONFIGURACION):
    """Procesa las consultas pendientes. Devuelve 0 si pudo ejecutar y 1 si no pudo arrancar."""
    try:
        configuracion = cargar_configuracion(ruta_configuracion)
    except (OSError, ValueError) as error:
        print(f"ERROR de configuración: {error}", file=sys.stderr)
        return 1

    carpeta_proyecto = ruta_configuracion.parent
    try:
        guardar = GuardarEstado(str(carpeta_proyecto / configuracion["state_file"]))
    except ErrorEstadoCorrupto as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    validador = ValidadorContrato()
    archivos = listar_archivos_consultas(carpeta_proyecto / configuracion["inbox_dir"])
    pendientes = [ruta for ruta in archivos if guardar.necesita_procesarse(ruta.stem)]
    if not pendientes:
        print("No hay consultas pendientes.")

    for lote in formar_lotes(pendientes, configuracion["batch_size"]):
        consultas = preparar_lote(lote, guardar)
        if consultas:
            procesar_lote(consultas, configuracion, guardar, validador)

    resumen = guardar.resumen()
    print(
        f"Resumen: {resumen['resolved']} resolved, "
        f"{resumen['needs_review']} needs_review, {resumen['error']} error."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
