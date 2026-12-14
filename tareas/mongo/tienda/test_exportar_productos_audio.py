import contextlib
import io
import runpy
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import MagicMock, mock_open, patch


SCRIPT = Path(__file__).with_name("exportarProductosAudio.py")


class ExportarProductosTest(unittest.TestCase):
    def ejecutar(self, argumentos):
        cliente = MagicMock()
        coleccion = cliente.return_value.__enter__.return_value["tienda"]["productos"]
        pymongo = types.ModuleType("pymongo")
        pymongo.MongoClient = cliente
        errores = types.ModuleType("pymongo.errors")
        errores.PyMongoError = type("PyMongoError", (Exception,), {})
        with (
            patch.dict(sys.modules, {"pymongo": pymongo, "pymongo.errors": errores}),
            patch.object(sys, "argv", [str(SCRIPT), *argumentos]),
            patch("builtins.open", mock_open()),
            contextlib.redirect_stdout(io.StringIO()),
            contextlib.redirect_stderr(io.StringIO()),
        ):
            runpy.run_path(str(SCRIPT))
        return coleccion.find.call_args.args[0]

    def test_filtros_de_precio(self):
        casos = [
            ([], None),
            (["--precio", "50"], {"$eq": 50}),
            (["--precio", "20.5-50"], {"$gte": 20.5, "$lte": 50}),
            (["--precio", "20-"], {"$gte": 20}),
            (["--precio=-50"], {"$lte": 50}),
            (["--precio", "0-0"], {"$gte": 0, "$lte": 0}),
        ]
        for argumentos, esperado in casos:
            with self.subTest(argumentos=argumentos):
                filtro = self.ejecutar(argumentos)
                self.assertEqual(filtro.get("precio"), esperado)
                self.assertIn("categoria", filtro)
                self.assertIn("$or", filtro)

    def test_precios_invalidos(self):
        for valor in ("", "-", "abc", "50-20", "1-2-3", "1e2", "9223372036854775808"):
            with self.subTest(valor=valor), self.assertRaises(SystemExit) as error:
                self.ejecutar([f"--precio={valor}"])
            self.assertEqual(error.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
