"""Lectura y agrupación de los archivos de consultas."""


def listar_archivos_consultas(carpeta):
    """Lista los archivos .txt de la carpeta en orden por nombre."""
    archivos = []
    for ruta in sorted(carpeta.iterdir()):
        if ruta.suffix == ".txt" and ruta.is_file():
            archivos.append(ruta)
    return archivos


def leer_consulta(ruta):
    """Arma el objeto que se envía a n8n a partir de un archivo .txt."""
    return {
        "id": ruta.stem,
        "question": ruta.read_text(encoding="utf-8"),
    }


def formar_lotes(archivos, cantidad):
    """Entrega grupos consecutivos de hasta la cantidad indicada."""
    for inicio in range(0, len(archivos), cantidad):
        yield archivos[inicio:inicio + cantidad]
