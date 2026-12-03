# tests/test_logica.py
# Pruebas automáticas de STELLAR ASSAULT.
import tempfile
import unittest
from pathlib import Path
from config import configuracion_oleada
from ranking import registrar, leer, nombre_valido

class Pruebas(unittest.TestCase):
    def test_cinco_y_supervivencia(self):
        """Debe continuar después de la oleada 5."""
        self.assertEqual(configuracion_oleada(5)["meta"], 30)
        self.assertGreater(configuracion_oleada(6)["meta"], 30)
        self.assertLessEqual(configuracion_oleada(99)["rapidez"], 1.85)

    def test_nombre(self):
        """Debe validar el nombre del jugador."""
        self.assertEqual(nombre_valido("  Ana  Maria "), "Ana Maria")
        self.assertIsNone(nombre_valido(""))
        self.assertIsNone(nombre_valido("a" * 16))

    def test_top_diez(self):
        """Debe conservar diez resultados."""
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "ranking.json"
            for i in range(12):
                self.assertTrue(registrar(f"Alumno{i}", i * 100, 1, ruta))
            datos = leer(ruta)
            self.assertEqual(len(datos), 10)
            self.assertEqual(datos[0]["puntos"], 1100)
            self.assertEqual(datos[-1]["puntos"], 200)

if __name__ == "__main__":
    unittest.main()