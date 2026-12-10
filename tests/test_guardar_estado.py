import json
import os
import tempfile
import unittest
from unittest import mock

from centro_horizonte.errores import ErrorEstadoCorrupto
from centro_horizonte.guardar_estado import GuardarEstado

RESOLVED = {"id": "c1", "category": "cursos", "status": "resolved",
            "answer": "8 semanas.", "reason": None, "sources": ["cursos"]}
REVIEW = {"id": "c2", "category": "calendario", "status": "needs_review",
          "answer": None, "reason": "Sin información publicada.", "sources": []}


class GuardarEstadoTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.path = os.path.join(self.dir.name, "data", "state.json")

    def read_disk(self):
        with open(self.path, encoding="utf-8") as fh:
            return json.load(fh)

    def test_primera_ejecucion_sin_archivo(self):
        store = GuardarEstado(self.path)
        self.assertTrue(store.necesita_procesarse("c1"))
        self.assertEqual(store.resumen(),
                         {"resolved": 0, "needs_review": 0, "error": 0})

    def test_registrar_resultado_persiste_en_disco(self):
        GuardarEstado(self.path).registrar_resultado("c1", RESOLVED)
        saved = self.read_disk()["c1"]
        self.assertEqual(saved["status"], "resolved")
        self.assertEqual(saved["attempts"], 1)
        self.assertIn("updated_at", saved)

    def test_no_reenvia_resolved_ni_needs_review(self):
        store = GuardarEstado(self.path)
        store.registrar_resultado("c1", RESOLVED)
        store.registrar_resultado("c2", REVIEW)
        again = GuardarEstado(self.path)          # "nueva ejecución"
        self.assertFalse(again.necesita_procesarse("c1"))
        self.assertFalse(again.necesita_procesarse("c2"))
        self.assertTrue(again.necesita_procesarse("c3"))

    def test_error_se_reintenta_y_cuenta_intentos(self):
        store = GuardarEstado(self.path)
        store.registrar_error("c1", "El Webhook devolvió HTTP 500")
        self.assertTrue(GuardarEstado(self.path).necesita_procesarse("c1"))
        store.registrar_error("c1", "timeout")
        self.assertEqual(self.read_disk()["c1"]["attempts"], 2)

    def test_error_luego_resuelta_limpia_el_error(self):
        store = GuardarEstado(self.path)
        store.registrar_error("c1", "timeout")
        store.registrar_resultado("c1", RESOLVED)
        saved = self.read_disk()["c1"]
        self.assertEqual(saved["status"], "resolved")
        self.assertNotIn("error", saved)
        self.assertEqual(saved["attempts"], 2)

    def test_un_error_no_pisa_otras_consultas(self):
        store = GuardarEstado(self.path)
        store.registrar_resultado("c1", RESOLVED)
        store.registrar_error("c2", "timeout")
        data = self.read_disk()
        self.assertEqual(data["c1"]["status"], "resolved")
        self.assertEqual(data["c2"]["status"], "error")

    def test_no_se_reescribe_una_finalizada(self):
        store = GuardarEstado(self.path)
        store.registrar_resultado("c1", RESOLVED)
        with self.assertRaises(ValueError):
            store.registrar_error("c1", "x")
        self.assertEqual(self.read_disk()["c1"]["status"], "resolved")

    def test_archivo_corrupto_corta_y_no_se_modifica(self):
        os.makedirs(os.path.dirname(self.path))
        casos = [b"", b"{roto", b"[1, 2]", b'{"c1": 5}', b"\xff\xfe"]
        for contenido in casos:
            with self.subTest(contenido=contenido):
                with open(self.path, "wb") as fh:
                    fh.write(contenido)
                with self.assertRaises(ErrorEstadoCorrupto):
                    GuardarEstado(self.path)
                with open(self.path, "rb") as fh:
                    self.assertEqual(fh.read(), contenido)

    def test_corte_a_mitad_de_escritura_deja_el_estado_anterior(self):
        store = GuardarEstado(self.path)
        store.registrar_resultado("c1", RESOLVED)
        antes = self.read_disk()
        with mock.patch("centro_horizonte.guardar_estado.os.replace", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                store.registrar_resultado("c2", REVIEW)
        self.assertEqual(self.read_disk(), antes)
        self.assertFalse(os.path.exists(self.path + ".tmp"))

    def test_tildes_legibles_en_el_json(self):
        r = dict(RESOLVED, answer="Inscripción abierta")
        GuardarEstado(self.path).registrar_resultado("c1", r)
        with open(self.path, encoding="utf-8") as fh:
            self.assertIn("Inscripción", fh.read())


if __name__ == "__main__":
    unittest.main()
