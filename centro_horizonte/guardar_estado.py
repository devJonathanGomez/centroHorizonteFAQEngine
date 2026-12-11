"""Persistencia del estado de las consultas en un único JSON."""

import json
import os
from datetime import datetime

from .errores import ErrorEstadoCorrupto

ESTADOS_FINALES = frozenset({"resolved", "needs_review"})
CAMPOS_RESULTADO = ("id", "category", "status", "answer", "reason", "sources")


class GuardarEstado:
    """Diccionario {id: registro} guardado en data/state.json.

    Solo esta clase lee o escribe el archivo. Todas las operaciones que
    modifican el estado lo guardan de inmediato.
    """

    def __init__(self, ruta="data/state.json"):
        self._ruta = ruta
        self._datos = self._cargar()

    def _cargar(self):
        if not os.path.exists(self._ruta):
            return {}
        try:
            with open(self._ruta, encoding="utf-8") as archivo:
                datos = json.load(archivo)
        except (OSError, ValueError) as error:
            raise ErrorEstadoCorrupto(
                f"No se pudo leer {self._ruta}: {error}. "
                "No se sobrescribió; revisalo o restauralo antes de continuar."
            ) from error
        if not isinstance(datos, dict) or not all(
            isinstance(v, dict) for v in datos.values()
        ):
            raise ErrorEstadoCorrupto(
                f"{self._ruta} no tiene la forma esperada "
                "(un objeto con un registro por id). No se sobrescribió."
            )
        return datos

    def _guardar(self):
        carpeta = os.path.dirname(self._ruta) or "."
        os.makedirs(carpeta, exist_ok=True)
        temporal = self._ruta + ".tmp"
        try:
            with open(temporal, "w", encoding="utf-8") as archivo:
                json.dump(self._datos, archivo, ensure_ascii=False, indent=2)
                archivo.flush()
                os.fsync(archivo.fileno())
            os.replace(temporal, self._ruta)
        except BaseException:
            if os.path.exists(temporal):
                os.remove(temporal)
            raise

    @staticmethod
    def _ahora():
        return datetime.now().astimezone().isoformat(timespec="seconds")

    def obtener(self, identificador):
        """Devuelve una copia del registro, o None si no existe."""
        registro = self._datos.get(identificador)
        return dict(registro) if registro is not None else None

    def necesita_procesarse(self, identificador):
        """False si la consulta ya está resolved o needs_review."""
        registro = self._datos.get(identificador)
        return registro is None or registro.get("status") not in ESTADOS_FINALES

    def registrar_resultado(self, identificador, resultado):
        """Guarda una respuesta ya validada (resolved o needs_review)."""
        self._asegurar_no_finalizada(identificador)
        registro = {campo: resultado[campo] for campo in CAMPOS_RESULTADO}
        registro["attempts"] = self._intentos(identificador) + 1
        registro["updated_at"] = self._ahora()
        self._datos[identificador] = registro
        self._guardar()

    def registrar_error(self, identificador, motivo, ultima_respuesta=None):
        """Registra un fallo técnico. Se reintentará en la próxima ejecución."""
        self._asegurar_no_finalizada(identificador)
        registro = {
            "id": identificador,
            "status": "error",
            "error": motivo,
            "attempts": self._intentos(identificador) + 1,
            "updated_at": self._ahora(),
        }
        if ultima_respuesta is not None:
            registro["last_response"] = ultima_respuesta
        self._datos[identificador] = registro
        self._guardar()

    def _asegurar_no_finalizada(self, identificador):
        if not self.necesita_procesarse(identificador):
            raise ValueError(
                f"{identificador} ya está finalizada; usá un identificador nuevo "
                "para una nueva prueba."
            )

    def _intentos(self, identificador):
        return self._datos.get(identificador, {}).get("attempts", 0)

    def resumen(self):
        """Cantidad de consultas por estado, para el resumen final."""
        cuentas = {"resolved": 0, "needs_review": 0, "error": 0}
        for registro in self._datos.values():
            estado = registro.get("status")
            if estado in cuentas:
                cuentas[estado] += 1
        return cuentas
