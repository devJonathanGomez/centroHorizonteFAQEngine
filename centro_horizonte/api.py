"""Sirve el chat inmediato y la demostración por lotes del Centro Horizonte."""

import argparse
import json
import re
import socket
import stat
from contextlib import ExitStack
from functools import partial
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from ipaddress import IPv4Address
from pathlib import Path
from shutil import copyfile
from string import Template
from tempfile import TemporaryDirectory
from threading import Lock, Thread
from time import time_ns
from urllib.parse import urlsplit
from uuid import uuid4
from zipfile import BadZipFile, ZipFile
from zlib import error as ErrorCompresion

import segno

from . import processor
from .configuracion import cargar_configuracion
from .errores import ErrorContrato, ErrorEstadoCorrupto
from .guardar_estado import GuardarEstado
from .http_client import WebhookError, call_n8n
from .validador import ValidadorContrato

WEBHOOK_PREDETERMINADO = "http://127.0.0.1:5678/webhook/consultas"
IP_LOCAL = "127.0.0.1"
FRONTEND = Path(__file__).resolve().parents[1] / "presentacion" / "frontend"
RECURSOS = {
    "/estilos.css": "text/css; charset=utf-8",
    "/chat.js": "text/javascript; charset=utf-8",
}
LIMITE_PREGUNTA = 4_000
LIMITE_CUERPO = 32 * 1024
LIMITE_ZIP = 16 * 1024 * 1024
LIMITE_EXTRAIDO = 32 * 1024 * 1024
NOMBRE_CONSULTA = re.compile(r'[^<>:"/\\|?*\x00-\x1f]+\.txt')
RUTAS_BASE = {"knowledge_base.md", "knowledge/knowledge_base.md"}


class _EstadoDeCarga(GuardarEstado):
    def descartar_consultas(self, identificadores):
        """Quita los resultados de consultas cuyos archivos se reemplazaron."""
        afectados = self._datos.keys() & set(identificadores)
        if afectados:
            anteriores = self._datos
            self._datos = {id_: registro for id_, registro in anteriores.items() if id_ not in afectados}
            try:
                self._guardar()
            except BaseException:
                self._datos = anteriores
                raise


def leer_zip(cuerpo):
    """Lee solo archivos reconocidos en UTF-8, sin extraer rutas del ZIP."""
    base = None
    consultas = {}
    nombres = set()
    total = 0
    try:
        with ZipFile(BytesIO(cuerpo)) as zip_consultas:
            for archivo in zip_consultas.infolist():
                ruta = archivo.filename
                es_base = ruta in RUTAS_BASE
                nombre = ruta.removeprefix("inbox/")
                if not es_base and not (ruta.startswith("inbox/") and NOMBRE_CONSULTA.fullmatch(nombre)):
                    continue
                if stat.S_ISLNK(archivo.external_attr >> 16) or archivo.orig_filename != ruta:
                    raise ValueError("El ZIP contiene una entrada inválida para la base o el inbox.")
                clave = "knowledge_base.md" if es_base else f"inbox/{nombre.casefold()}"
                if clave in nombres:
                    raise ValueError("El ZIP tiene archivos repetidos para la base o el inbox.")
                nombres.add(clave)
                total += archivo.file_size
                if total > LIMITE_EXTRAIDO:
                    raise ValueError("La base y las consultas juntas superan los 32 MiB descomprimidos.")
                contenido = zip_consultas.read(archivo)
                contenido.decode("utf-8")
                if es_base:
                    base = contenido
                else:
                    consultas[nombre] = contenido
    except UnicodeDecodeError as error:
        raise ValueError("La base y las consultas deben estar en UTF-8.") from error
    except (BadZipFile, EOFError, ErrorCompresion, NotImplementedError, OSError, RuntimeError) as error:
        raise ValueError("No se pudo leer el ZIP. Comprobá que sea válido y no tenga contraseña.") from error
    return base, consultas


def reemplazar_archivos(ruta_base, inbox, ruta_estado, base, consultas):
    """Prepara los archivos y restaura los originales si falla el reemplazo."""
    with ExitStack() as temporales, ExitStack() as deshacer:
        if base is not None:
            ruta_base.parent.mkdir(parents=True, exist_ok=True)
            carpeta = Path(temporales.enter_context(TemporaryDirectory(dir=ruta_base.parent)))
            nueva_base = carpeta / "nueva"
            nueva_base.write_bytes(base)
            if ruta_base.exists():
                respaldo = carpeta / "anterior"
                copyfile(ruta_base, respaldo)
                nueva_base.replace(ruta_base)
                deshacer.callback(respaldo.replace, ruta_base)
            else:
                nueva_base.replace(ruta_base)
                deshacer.callback(ruta_base.unlink)

        if consultas:
            inbox.mkdir(parents=True, exist_ok=True)
            anteriores = [ruta for ruta in inbox.iterdir() if ruta.suffix.lower() == ".txt" and ruta.is_file()]
            estado = _EstadoDeCarga(str(ruta_estado))
            carpeta = Path(temporales.enter_context(TemporaryDirectory(dir=inbox)))
            nuevas = []
            for i, (nombre, contenido) in enumerate(consultas.items()):
                temporal = carpeta / f"nueva-{i}"
                temporal.write_bytes(contenido)
                nuevas.append((temporal, inbox / nombre))

            for i, ruta in enumerate(anteriores):
                respaldo = carpeta / f"anterior-{i}"
                ruta.replace(respaldo)
                deshacer.callback(respaldo.replace, ruta)
            for temporal, destino in nuevas:
                temporal.replace(destino)
                deshacer.callback(destino.unlink)

            identificadores = {ruta.stem for ruta in anteriores}
            identificadores.update(destino.stem for _, destino in nuevas)
            estado.descartar_consultas(identificadores)

        deshacer.pop_all()


def consultar(pregunta, webhook_url):
    """Envía una pregunta como lote de un elemento y valida su resultado."""
    identificador = f"chat-{uuid4().hex}"
    carga = {"queries": [{"id": identificador, "question": pregunta}]}
    respuesta = call_n8n(webhook_url, carga)
    resultado = ValidadorContrato().validar_lote(respuesta, [identificador])[identificador]
    if isinstance(resultado, ErrorContrato):
        raise resultado
    return resultado


class LotesWeb:
    def __init__(self, ruta_configuracion):
        self.ruta_configuracion = ruta_configuracion
        self.bloqueo = Lock()
        self.estado_en_proceso = None

    def rutas(self):
        config = cargar_configuracion(self.ruta_configuracion)
        raiz = self.ruta_configuracion.parent
        return raiz / config["inbox_dir"], raiz / config["state_file"]

    def agregar(self, pregunta):
        with self.bloqueo:
            return self._guardar_pregunta(pregunta)

    def _guardar_pregunta(self, pregunta):
        inbox, _ = self.rutas()
        inbox.mkdir(parents=True, exist_ok=True)
        identificador = f"qr-{time_ns()}-{uuid4().hex}"
        ruta = inbox / f"{identificador}.txt"
        temporal = ruta.with_suffix(".tmp")
        try:
            temporal.write_text(pregunta + "\n", encoding="utf-8")
            temporal.replace(ruta)
        finally:
            temporal.unlink(missing_ok=True)
        return identificador

    def listar(self):
        with self.bloqueo:
            return self._listar_consultas()

    def _listar_consultas(self):
        inbox, ruta_estado = self.rutas()
        procesando = self.estado_en_proceso is not None
        estado = self.estado_en_proceso if procesando else GuardarEstado(str(ruta_estado))
        consultas = []
        for ruta in sorted(inbox.glob("qr-*.txt"), reverse=True):
            if not ruta.is_file():
                continue
            resultado = estado.obtener(ruta.stem) or {"status": "pending"}
            consultas.append({
                "id": ruta.stem,
                "question": ruta.read_text(encoding="utf-8").strip(),
                "status": resultado["status"],
                "answer": resultado.get("answer"),
                "reason": resultado.get("reason"),
                "sources": resultado.get("sources", []),
                "error": resultado.get("error"),
                "updated_at": resultado.get("updated_at"),
            })
        return {"consultas": consultas, "procesando": procesando}

    def cargar_zip(self, cuerpo):
        base, consultas = leer_zip(cuerpo)
        with self.bloqueo:
            if self.estado_en_proceso is not None:
                return None
            ruta_base = self.ruta_configuracion.parent / "knowledge" / "knowledge_base.md"
            inbox, ruta_estado = self.rutas() if consultas else (None, None)
            reemplazar_archivos(ruta_base, inbox, ruta_estado, base, consultas)
        return {"base_reemplazada": base is not None, "consultas_cargadas": len(consultas)}

    def procesar(self):
        _, ruta_estado = self.rutas()
        with self.bloqueo:
            if self.estado_en_proceso is not None:
                return None
            # El panel sigue mostrando las nuevas preguntas mientras el procesador escribe.
            self.estado_en_proceso = GuardarEstado(str(ruta_estado))

        try:
            return processor.main(self.ruta_configuracion) == 0
        finally:
            with self.bloqueo:
                self.estado_en_proceso = None


class APIHTTPHandler(BaseHTTPRequestHandler):
    timeout = 10

    def __init__(self, *args, webhook_url, lotes, **kwargs):
        self.webhook_url = webhook_url
        self.lotes = lotes
        super().__init__(*args, **kwargs)

    def es_operador(self):
        puerto = self.server.server_port
        return (
            self.server.server_address[0] == IP_LOCAL
            and self.client_address[0] == IP_LOCAL
            and self.headers.get("Host") in {f"{IP_LOCAL}:{puerto}", f"localhost:{puerto}"}
        )

    def do_GET(self):
        if self.path in RECURSOS:
            contenido = (FRONTEND / self.path[1:]).read_bytes()
            self.responder(HTTPStatus.OK, RECURSOS[self.path], contenido)
        elif self.path in {"/", "/preguntar"}:
            compartida = self.path == "/preguntar"
            self.mostrar_pagina(
                "index.html",
                compartida="true" if compartida else "false",
                titulo_chat="titulo-formulario" if compartida else "titulo-chat",
                ocultar_enlace="" if not compartida and self.es_operador() else "hidden",
                ocultar_inmediato="hidden" if compartida else "",
                ocultar_por_lotes="" if compartida else "hidden",
            )
        elif self.path == "/qr" and self.es_operador():
            url = self.server.url_compartida
            self.mostrar_pagina(
                "qr.html",
                url=url or "/preguntar",
                ocultar_qr="" if url else "hidden",
                cargar_qr='src="/qr.png"' if url else "",
                ocultar_aviso_local="hidden" if url else "",
            )
        elif self.path == "/qr.png" and self.es_operador() and self.server.url_compartida:
            imagen = BytesIO()
            segno.make_qr(self.server.url_compartida, error="m").save(imagen, kind="png", scale=8)
            self.responder(HTTPStatus.OK, "image/png", imagen.getvalue())
        elif self.path == "/cargar" and self.es_operador():
            self.mostrar_pagina("cargar.html")
        elif self.path == "/api/lotes" and self.es_operador():
            try:
                self.responder_json(HTTPStatus.OK, self.lotes.listar())
            except (OSError, ValueError, ErrorEstadoCorrupto) as error:
                self.error_de_lotes(error)
        else:
            self.send_error(HTTPStatus.NOT_FOUND)

    def do_POST(self):
        if self.path == "/cargar" and self.es_operador():
            self.cargar_zip()
            return

        if self.path == "/api/lotes" and self.es_operador():
            if self.es_json():
                self.procesar_lotes()
            return

        if self.path not in {"/api/consultas", "/api/inbox"}:
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        pregunta = self.leer_pregunta()
        if pregunta is None:
            return

        if self.path == "/api/inbox":
            try:
                identificador = self.lotes.agregar(pregunta)
            except (OSError, ValueError) as error:
                self.error_de_lotes(error)
            else:
                self.responder_json(HTTPStatus.CREATED, {"id": identificador, "status": "pending"})
            return

        try:
            resultado = consultar(pregunta, self.webhook_url)
        except WebhookError:
            self.responder_json(HTTPStatus.BAD_GATEWAY, {
                "error": "No pudimos obtener una respuesta del motor de consultas. Podés volver a intentar.",
            })
        except ErrorContrato:
            self.responder_json(HTTPStatus.BAD_GATEWAY, {
                "error": "El motor devolvió una respuesta que no cumple el formato esperado.",
            })
        else:
            self.responder_json(HTTPStatus.OK, resultado)

    def procesar_lotes(self):
        try:
            terminado = self.lotes.procesar()
        except (OSError, ValueError, ErrorEstadoCorrupto) as error:
            self.error_de_lotes(error)
            return

        if terminado is None:
            self.responder_json(HTTPStatus.CONFLICT, {"error": "Ya hay un procesamiento en curso."})
        elif terminado:
            self.responder_json(HTTPStatus.OK, {"procesado": True})
        else:
            self.responder_json(HTTPStatus.INTERNAL_SERVER_ERROR, {
                "error": "El procesador no pudo arrancar. Revisá la terminal.",
            })

    def cargar_zip(self):
        if self.headers.get_content_type() != "application/zip":
            self.responder_json(HTTPStatus.UNSUPPORTED_MEDIA_TYPE, {"error": "Seleccioná un archivo ZIP."})
            return
        try:
            cantidad = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            cantidad = 0
        if cantidad <= 0:
            self.responder_json(HTTPStatus.BAD_REQUEST, {"error": "El archivo ZIP está vacío."})
            return
        if cantidad > LIMITE_ZIP:
            self.responder_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, {"error": "El ZIP supera los 16 MiB."})
            return
        cuerpo = self.rfile.read(cantidad)
        if len(cuerpo) != cantidad:
            self.responder_json(HTTPStatus.BAD_REQUEST, {"error": "La carga del ZIP quedó incompleta."})
            return

        try:
            resultado = self.lotes.cargar_zip(cuerpo)
        except ValueError as error:
            self.responder_json(HTTPStatus.BAD_REQUEST, {"error": str(error)})
        except (OSError, ErrorEstadoCorrupto) as error:
            self.error_de_lotes(error)
        else:
            if resultado is None:
                self.responder_json(HTTPStatus.CONFLICT, {"error": "Esperá a que termine el procesamiento por lotes."})
            else:
                self.responder_json(HTTPStatus.OK, resultado)

    def error_de_lotes(self, error):
        self.log_error("Flujo por lotes: %s", error)
        self.responder_json(HTTPStatus.INTERNAL_SERVER_ERROR, {
            "error": "No se pudo acceder al flujo por lotes. Revisá config.json y la terminal.",
        })

    def es_json(self):
        if self.headers.get_content_type() == "application/json":
            return True
        self.responder_json(HTTPStatus.UNSUPPORTED_MEDIA_TYPE, {"error": "Enviá el cuerpo en formato JSON."})
        return False

    def leer_pregunta(self):
        if not self.es_json():
            return None

        try:
            cantidad = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            cantidad = 0
        if cantidad > LIMITE_CUERPO:
            self.responder_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, {"error": "La consulta es demasiado extensa."})
            return None

        try:
            cuerpo = json.loads(self.rfile.read(max(cantidad, 0)).decode("utf-8"))
            pregunta = cuerpo.get("question") if isinstance(cuerpo, dict) else None
        except (ValueError, RecursionError):
            pregunta = None

        if not isinstance(pregunta, str) or not pregunta.strip():
            self.responder_json(HTTPStatus.BAD_REQUEST, {"error": "Escribí una pregunta para enviar."})
            return None
        pregunta = pregunta.strip()
        if len(pregunta) > LIMITE_PREGUNTA:
            self.responder_json(HTTPStatus.BAD_REQUEST, {"error": "Usá hasta 4.000 caracteres por pregunta."})
            return None
        try:
            pregunta.encode("utf-8")
        except UnicodeEncodeError:
            self.responder_json(HTTPStatus.BAD_REQUEST, {"error": "La pregunta contiene caracteres inválidos."})
            return None
        return pregunta

    def mostrar_pagina(self, archivo, **datos):
        plantilla = Template((FRONTEND / archivo).read_text(encoding="utf-8"))
        contenido = plantilla.substitute(datos).encode("utf-8")
        self.responder(HTTPStatus.OK, "text/html; charset=utf-8", contenido)

    def responder_json(self, estado, datos):
        self.responder(estado, "application/json; charset=utf-8", json.dumps(datos).encode("utf-8"))

    def responder(self, estado, tipo, contenido):
        self.send_response(estado)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(contenido)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(contenido)

    def end_headers(self):
        self.send_header("Content-Security-Policy", "default-src 'self'; form-action 'self'; frame-ancestors 'none'")
        super().end_headers()


def detectar_ip_lan():
    # Una conexión UDP obtiene la interfaz de salida sin enviar datos.
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as conexion:
        conexion.connect(("192.0.2.1", 9))
        return conexion.getsockname()[0]


def crear_servidor(webhook_url=WEBHOOK_PREDETERMINADO, puerto=8000, *, ip=IP_LOCAL, lotes=None):
    if lotes is None:
        lotes = LotesWeb(processor.RUTA_CONFIGURACION)
    handler = partial(APIHTTPHandler, webhook_url=webhook_url, lotes=lotes)
    servidor = ThreadingHTTPServer((ip, puerto), handler)
    servidor.url_compartida = None
    return servidor


def main():
    parser = argparse.ArgumentParser(description="Inicia el chat y la demostración por lotes del Centro Horizonte.")
    parser.add_argument("--webhook-url", default=WEBHOOK_PREDETERMINADO, help="URL del webhook para el chat inmediato")
    parser.add_argument("--lan", nargs="?", const="auto", metavar="IP", help="comparte el formulario mediante una IPv4")
    args = parser.parse_args()

    try:
        url = urlsplit(args.webhook_url)
        if url.scheme not in {"http", "https"} or not url.hostname:
            raise ValueError
    except ValueError:
        parser.error("--webhook-url requiere una URL HTTP o HTTPS válida")

    ip_lan = None
    if args.lan is not None:
        try:
            direccion = IPv4Address(detectar_ip_lan() if args.lan == "auto" else args.lan)
            if direccion.is_loopback or direccion.is_unspecified or direccion.is_multicast:
                raise ValueError
            ip_lan = str(direccion)
        except (OSError, ValueError):
            parser.error("indicá una dirección IPv4 de este equipo con --lan IP")

    puerto = 8000
    lotes = LotesWeb(processor.RUTA_CONFIGURACION)
    with ExitStack() as recursos:
        try:
            local = recursos.enter_context(crear_servidor(args.webhook_url, puerto, lotes=lotes))
            if ip_lan:
                red = recursos.enter_context(crear_servidor(args.webhook_url, puerto, ip=ip_lan, lotes=lotes))
                Thread(target=red.serve_forever, daemon=True).start()
                recursos.callback(red.shutdown)
                local.url_compartida = f"http://{ip_lan}:{puerto}/preguntar"
        except OSError as error:
            parser.exit(1, f"No se pudo iniciar la API en el puerto {puerto}. {error}\n")

        print(
            f"Chat: http://{IP_LOCAL}:{puerto}/\n"
            f"Panel QR: http://{IP_LOCAL}:{puerto}/qr\n"
            f"Cargar ZIP: http://{IP_LOCAL}:{puerto}/cargar",
            flush=True,
        )
        if local.url_compartida:
            print(f"Formulario compartido: {local.url_compartida}", flush=True)
        try:
            local.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
