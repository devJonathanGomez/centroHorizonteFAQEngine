import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class ArranqueTest(unittest.TestCase):
    def test_arranca_como_modulo_con_la_configuracion_de_la_raiz(self):
        proyecto = Path(__file__).resolve().parent.parent

        with tempfile.TemporaryDirectory() as carpeta:
            raiz = Path(carpeta)
            shutil.copytree(
                proyecto / "centro_horizonte",
                raiz / "centro_horizonte",
                ignore=shutil.ignore_patterns("__pycache__"),
            )
            shutil.copyfile(proyecto / "config.example.json", raiz / "config.json")
            (raiz / "inbox").mkdir()
            (raiz / "data").mkdir()
            estado = {"consulta_sintetica": {"status": "resolved"}}
            (raiz / "data" / "state.json").write_text(json.dumps(estado), encoding="utf-8")

            resultado = subprocess.run(
                [sys.executable, "-m", "centro_horizonte.processor"],
                cwd=raiz,
                capture_output=True,
                text=True,
                timeout=10,
            )

        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertIn("No hay consultas pendientes.", resultado.stdout)
        self.assertIn("1 resolved", resultado.stdout)
