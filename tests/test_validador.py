import unittest

from centro_horizonte.errores import ErrorContrato
from centro_horizonte.validador import ValidadorContrato


def resolved():
    return {"id": "c1", "category": "cursos", "status": "resolved",
            "answer": "El curso dura 8 semanas.", "reason": None,
            "sources": ["cursos"]}


def needs_review():
    return {"id": "c1", "category": "calendario", "status": "needs_review",
            "answer": None, "reason": "No hay información publicada.",
            "sources": []}


class ValidadorContratoTest(unittest.TestCase):
    def setUp(self):
        self.v = ValidadorContrato()

    def assertRejected(self, result, fragment):
        """Debe lanzar ErrorContrato y algún problema debe contener fragment."""
        with self.assertRaises(ErrorContrato) as ctx:
            self.v.validar(result, "c1")
        self.assertTrue(
            any(fragment in p for p in ctx.exception.problemas),
            f"{fragment!r} no aparece en {ctx.exception.problemas}",
        )

    def test_resolved_valida(self):
        self.v.validar(resolved(), "c1")

    def test_needs_review_valida_con_sources_vacia(self):
        self.v.validar(needs_review(), "c1")

    def test_no_es_un_objeto(self):
        self.assertRejected([], "no es un objeto JSON")

    def test_falta_una_propiedad(self):
        r = resolved(); del r["reason"]
        self.assertRejected(r, "faltantes")

    def test_sobra_una_propiedad(self):
        r = resolved(); r["extra"] = 1
        self.assertRejected(r, "no permitidas")

    def test_id_distinto_del_enviado(self):
        r = resolved(); r["id"] = "otro"
        self.assertRejected(r, "distinto del enviado")

    def test_categoria_invalida(self):
        r = resolved(); r["category"] = "deportes"
        self.assertRejected(r, "category inválida")

    def test_status_error_lo_rechaza(self):
        r = resolved(); r["status"] = "error"
        self.assertRejected(r, "status inválido")

    def test_tipos_raros_no_rompen_la_validacion(self):
        r = resolved(); r["category"] = ["cursos"]; r["status"] = {"a": 1}
        self.assertRejected(r, "category inválida")

    def test_resolved_con_answer_solo_espacios(self):
        r = resolved(); r["answer"] = "   "
        self.assertRejected(r, "answer no vacío")

    def test_resolved_con_reason(self):
        r = resolved(); r["reason"] = "algo"
        self.assertRejected(r, "reason null")

    def test_resolved_sin_fuentes(self):
        r = resolved(); r["sources"] = []
        self.assertRejected(r, "al menos una fuente")

    def test_needs_review_con_answer(self):
        r = needs_review(); r["answer"] = "respuesta"
        self.assertRejected(r, "answer null")

    def test_needs_review_sin_reason(self):
        r = needs_review(); r["reason"] = ""
        self.assertRejected(r, "reason no vacío")

    def test_fuente_horarios_no_es_fuente(self):
        r = resolved(); r["sources"] = ["horarios"]
        self.assertRejected(r, "fuentes inválidas")

    def test_fuente_duplicada(self):
        r = resolved(); r["sources"] = ["cursos", "cursos"]
        self.assertRejected(r, "duplicadas")

    def test_sources_como_string(self):
        r = resolved(); r["sources"] = "cursos"
        self.assertRejected(r, "debe ser una lista")

    def test_fuera_de_alcance_no_puede_ser_resolved(self):
        r = resolved(); r["category"] = "fuera_de_alcance"
        self.assertRejected(r, "fuera_de_alcance")

    def test_reporta_todos_los_problemas_juntos(self):
        r = resolved(); r["category"] = "x"; r["answer"] = ""; r["sources"] = []
        with self.assertRaises(ErrorContrato) as ctx:
            self.v.validar(r, "c1")
        self.assertEqual(len(ctx.exception.problemas), 3)


class BatchValidatorTest(unittest.TestCase):
    def setUp(self):
        self.v = ValidadorContrato()

    def result_for(self, id_, **cambios):
        r = resolved(); r["id"] = id_; r.update(cambios)
        return r

    def test_lote_valido_devuelve_un_resultado_por_id(self):
        resp = {"results": [self.result_for("a"), self.result_for("b")]}
        out = self.v.validar_lote(resp, ["a", "b"])
        self.assertEqual(list(out), ["a", "b"])
        self.assertEqual(out["a"]["id"], "a")

    def test_envoltura_invalida_rechaza_todo_el_lote(self):
        for resp in ([], {}, {"results": "x"}, {"otra": []}):
            with self.subTest(resp=resp):
                with self.assertRaises(ErrorContrato):
                    self.v.validar_lote(resp, ["a"])

    def test_un_elemento_invalido_solo_afecta_a_su_id(self):
        resp = {"results": [self.result_for("a"), self.result_for("b", category="x")]}
        out = self.v.validar_lote(resp, ["a", "b"])
        self.assertIsInstance(out["b"], ErrorContrato)
        self.assertNotIsInstance(out["a"], ErrorContrato)

    def test_id_sin_resultado_queda_en_error(self):
        out = self.v.validar_lote({"results": [self.result_for("a")]}, ["a", "b"])
        self.assertIn("no incluye resultado", str(out["b"]))

    def test_id_repetido_queda_en_error(self):
        resp = {"results": [self.result_for("a"), self.result_for("a")]}
        out = self.v.validar_lote(resp, ["a"])
        self.assertIn("repetido", str(out["a"]))

    def test_id_desconocido_se_ignora(self):
        resp = {"results": [self.result_for("a"), self.result_for("zzz")]}
        out = self.v.validar_lote(resp, ["a"])
        self.assertEqual(list(out), ["a"])

    def test_elemento_que_no_es_objeto_se_ignora(self):
        resp = {"results": ["texto", 5, self.result_for("a")]}
        out = self.v.validar_lote(resp, ["a"])
        self.assertNotIsInstance(out["a"], ErrorContrato)


if __name__ == "__main__":
    unittest.main()
