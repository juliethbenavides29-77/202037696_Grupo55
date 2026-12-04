"""Menú integrador del Grupo 55."""


import importlib.util
import json
from pathlib import Path


RAIZ = Path(__file__).resolve().parent
CARPETAS_OMITIDAS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
}


def buscar_pares():
    pares = []

    for archivo_json in RAIZ.rglob("*.json"):
        ruta_relativa = archivo_json.relative_to(RAIZ)

        if any(
            parte in CARPETAS_OMITIDAS
            for parte in ruta_relativa.parts
        ):
            continue

        archivo_py = archivo_json.with_suffix(".py")

        if not archivo_py.is_file():
            continue

        try:
            with archivo_json.open(encoding="utf-8") as entrada:
                metadata = json.load(entrada)
        except (OSError, json.JSONDecodeError) as error:
            print(f"No se pudo leer {ruta_relativa}: {error}")
            continue

        campos_requeridos = {
            "titulo",
            "autor",
            "intencion",
            "resultado",
        }

        if not isinstance(metadata, dict):
            print(f"El JSON debe contener un objeto: {ruta_relativa}")
            continue

        if not campos_requeridos.issubset(metadata):
            print(f"Faltan campos requeridos en {ruta_relativa}.")
            continue

        pares.append(
            {
                "json": archivo_json,
                "py": archivo_py,
                "carpeta": archivo_py.parent.relative_to(RAIZ),
                "metadata": metadata,
            }
        )

    return sorted(
        pares,
        key=lambda par: (
            str(par["carpeta"]).lower(),
            par["metadata"]["titulo"].lower(),
        ),
    )


def mostrar_arbol(pares):
    print("Scripts disponibles:")
    carpeta_actual = None

    for indice, par in enumerate(pares, start=1):
        carpeta = f"  - {par['carpeta']}/"

        if carpeta != carpeta_actual:
            print(carpeta)
            carpeta_actual = carpeta

        print(f"    {indice}. {par['metadata']['titulo']}")


def ejecutar_par(par):
    metadata = par["metadata"]

    print("=" * 60)
    print(f"Script: {metadata['titulo']}")
    print(f"Autor: {metadata['autor']}")
    print(f"Intención: {metadata['intencion']}")
    print(f"Resultado esperado: {metadata['resultado']}")
    print("=" * 60)

    nombre_modulo = f"script_{par['py'].stem}"
    especificacion = importlib.util.spec_from_file_location(
        nombre_modulo,
        par["py"],
    )

    if especificacion is None or especificacion.loader is None:
        print("No se pudo cargar el script.")
        return

    modulo = importlib.util.module_from_spec(especificacion)

    try:
        especificacion.loader.exec_module(modulo)
        funcion = getattr(modulo, "ejecutar", None)

        if not callable(funcion):
            print("El script debe definir una función ejecutar().")
            return

        resultado = funcion()

        if resultado is not None:
            print(f"\nResumen final: {resultado}")
    except Exception as error:
        print(f"El script terminó con un error: {error}")


def main():
    print("=" * 60)
    print("SISTEMA INTEGRADOR | Grupo 55")
    print("=" * 60)

    while True:
        pares = buscar_pares()

        if not pares:
            print("No se encontraron pares de archivos .py y .json.")
            return

        mostrar_arbol(pares)
        print("0. Salir")

        seleccion = input(
            "Seleccione el número del script que desea ejecutar: "
        ).strip()

        if seleccion == "0":
            print("Cierre del sistema integrador.")
            return

        try:
            indice = int(seleccion) - 1
            par = pares[indice]
        except (ValueError, IndexError):
            print("Opción inválida. Intente de nuevo.")
            continue

        print(f"Ejecutando {par['py'].name}...")
        ejecutar_par(par)
        input("Presione Enter para volver al menú...")


if __name__ == "__main__":
    main()
