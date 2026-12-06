"""Mini app de tareas por línea de comandos."""
import json
import sys
from pathlib import Path

ARCHIVO = Path("tareas.json")


def cargar(archivo=ARCHIVO):
    if not archivo.exists():
        return []
    return json.loads(archivo.read_text(encoding="utf-8"))


def guardar(tareas, archivo=ARCHIVO):
    archivo.write_text(json.dumps(tareas, ensure_ascii=False, indent=2), encoding="utf-8")


def agregar(tareas, texto):
    texto = texto.strip()
    if not texto:
        raise ValueError("La tarea no puede estar vacía")
    tareas.append({"texto": texto, "hecha": False})
    return tareas


def completar(tareas, numero):
    if not 1 <= numero <= len(tareas):
        raise IndexError(f"No existe la tarea {numero}")
    tareas[numero - 1]["hecha"] = True
    return tareas


def formatear(tareas):
    if not tareas:
        return "No hay tareas."
    lineas = []
    for i, t in enumerate(tareas, start=1):
        marca = "x" if t["hecha"] else " "
        lineas.append(f"{i}. [{marca}] {t['texto']}")
    return "\n".join(lineas)


def main(argv):
    tareas = cargar()
    if len(argv) >= 2 and argv[0] == "agregar":
        agregar(tareas, " ".join(argv[1:]))
        guardar(tareas)
        print("Tarea agregada.")
    elif len(argv) == 2 and argv[0] == "completar" and argv[1].isdigit():
        completar(tareas, int(argv[1]))
        guardar(tareas)
        print("Tarea completada.")
    elif argv == ["listar"] or not argv:
        print(formatear(tareas))
    else:
        print("Uso: python tareas.py [listar | agregar <texto> | completar <numero>]")


if __name__ == "__main__":
    main(sys.argv[1:])


# TODO: función borrar