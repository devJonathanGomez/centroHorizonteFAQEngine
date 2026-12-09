"""Excepciones propias del procesador."""


class ErrorContrato(Exception):
    """La respuesta de n8n no cumple el contrato de 6 campos."""

    def __init__(self, problemas):
        self.problemas = list(problemas)
        super().__init__("; ".join(self.problemas))


class ErrorEstadoCorrupto(Exception):
    """state.json existe pero no se puede leer como un diccionario JSON."""
