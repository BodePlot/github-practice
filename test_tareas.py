import unittest

from tareas import agregar, formatear


class TestTareas(unittest.TestCase):
    def test_agregar_tarea(self):
        tareas = agregar([], "comprar pan")
        self.assertEqual(tareas, [{"texto": "comprar pan", "hecha": False}])

    def test_no_acepta_tarea_vacia(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    def test_formatear_lista_vacia(self):
        self.assertEqual(formatear([]), "No hay tareas.")

    def test_formatear_tareas(self):
        tareas = [
            {"texto": "comprar pan", "hecha": False},
            {"texto": "estudiar git", "hecha": True},
        ]
        self.assertEqual(formatear(tareas), "1. [ ] comprar pan\n2. [x] estudiar git")


if __name__ == "__main__":
    unittest.main()
