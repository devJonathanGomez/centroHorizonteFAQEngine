"""Validación del contrato de respuesta de n8n (última barrera antes de guardar)."""

from .errores import ErrorContrato

CATEGORIAS = frozenset({
    "institucion", "cursos", "inscripciones", "horarios",
    "calendario", "certificaciones", "fuera_de_alcance",
})
ESTADOS = frozenset({"resolved", "needs_review"})
FUENTES = frozenset({
    "institucion", "cursos", "inscripciones", "calendario", "certificaciones",
})
CAMPOS = frozenset({"id", "category", "status", "answer", "reason", "sources"})


class ValidadorContrato:
    """Acepta o rechaza una respuesta de n8n. No corrige nada.

    La normalización (p. ej. quitar fuentes repetidas) es trabajo del nodo
    Code de n8n; acá solo se verifica.
    """

    def validar(self, resultado, id_esperado):
        """Lanza ErrorContrato con todos los problemas encontrados."""
        if not isinstance(resultado, dict):
            raise ErrorContrato(["la respuesta no es un objeto JSON"])

        claves = set(resultado)
        estructura = []
        if claves - CAMPOS:
            estructura.append(f"propiedades no permitidas: {sorted(claves - CAMPOS)}")
        if CAMPOS - claves:
            estructura.append(f"propiedades faltantes: {sorted(CAMPOS - claves)}")
        if estructura:
            raise ErrorContrato(estructura)

        problemas = []
        problemas += self._revisar_id(resultado["id"], id_esperado)
        problemas += self._revisar_categoria_estado(resultado)
        problemas += self._revisar_respuesta_motivo(resultado)
        problemas += self._revisar_fuentes(resultado)

        if problemas:
            raise ErrorContrato(problemas)

    @staticmethod
    def _revisar_id(valor, id_esperado):
        if not isinstance(valor, str):
            return ["id debe ser una cadena"]
        if valor != id_esperado:
            return [f"id {valor!r} distinto del enviado {id_esperado!r}"]
        return []

    @staticmethod
    def _revisar_categoria_estado(resultado):
        problemas = []
        categoria, estado = resultado["category"], resultado["status"]
        if not isinstance(categoria, str) or categoria not in CATEGORIAS:
            problemas.append(f"category inválida: {categoria!r}")
        if not isinstance(estado, str) or estado not in ESTADOS:
            problemas.append(f"status inválido: {estado!r}")
        elif estado == "resolved" and categoria == "fuera_de_alcance":
            problemas.append("una consulta fuera_de_alcance no puede ser resolved")
        return problemas

    @staticmethod
    def _revisar_respuesta_motivo(resultado):
        estado = resultado["status"]
        respuesta, motivo = resultado["answer"], resultado["reason"]
        problemas = []
        if estado == "resolved":
            if not isinstance(respuesta, str) or not respuesta.strip():
                problemas.append("resolved requiere answer no vacío")
            if motivo is not None:
                problemas.append("resolved requiere reason null")
        elif estado == "needs_review":
            if respuesta is not None:
                problemas.append("needs_review requiere answer null")
            if not isinstance(motivo, str) or not motivo.strip():
                problemas.append("needs_review requiere reason no vacío")
        return problemas

    @staticmethod
    def _revisar_fuentes(resultado):
        fuentes, estado = resultado["sources"], resultado["status"]
        if not isinstance(fuentes, list):
            return ["sources debe ser una lista"]
        problemas = []
        invalidas = [f for f in fuentes if not isinstance(f, str) or f not in FUENTES]
        if invalidas:
            problemas.append(f"fuentes inválidas: {invalidas!r}")
        elif len(set(fuentes)) != len(fuentes):
            problemas.append(f"fuentes duplicadas: {fuentes!r}")
        if estado == "resolved" and not fuentes:
            problemas.append("resolved requiere al menos una fuente")
        return problemas

    def validar_lote(self, respuesta, ids_esperados):
        """Valida la respuesta de un lote y devuelve {id: resultado | ErrorContrato}.

        Lanza ErrorContrato solo si la envoltura entera es inválida. Un
        problema en un elemento afecta únicamente a su id.
        """
        resultados = respuesta.get("results") if isinstance(respuesta, dict) else None
        if not isinstance(resultados, list):
            raise ErrorContrato(['la respuesta del lote debe ser un objeto con la lista "results"'])

        esperados = list(ids_esperados)
        buscados = set(esperados)
        encontrados, repetidos = {}, set()
        for elemento in resultados:
            id_elemento = elemento.get("id") if isinstance(elemento, dict) else None
            if not isinstance(id_elemento, str) or id_elemento not in buscados:
                continue  # no se puede atribuir a ninguna consulta enviada
            if id_elemento in encontrados:
                repetidos.add(id_elemento)
            encontrados[id_elemento] = elemento

        por_id = {}
        for identificador in esperados:
            if identificador in repetidos:
                por_id[identificador] = ErrorContrato(["id repetido en la respuesta del lote"])
            elif identificador not in encontrados:
                por_id[identificador] = ErrorContrato(["el lote no incluye resultado para este id"])
            else:
                try:
                    self.validar(encontrados[identificador], identificador)
                    por_id[identificador] = encontrados[identificador]
                except ErrorContrato as error:
                    por_id[identificador] = error
        return por_id
