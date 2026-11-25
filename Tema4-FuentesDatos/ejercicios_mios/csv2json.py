r"""Conversión sencilla entre CSV y JSON.

Ejemplos:
    python csv2json.py csv-a-json ..\recursos\datos.csv ..\recursos\datos.json
    python csv2json.py json-a-csv ..\recursos\datos.json ..\recursos\datos_convertido.csv

Ejecuta estos comandos desde la carpeta ejercicios_mios.

El JSON tabular es una lista de diccionarios, como `datos01.json` del tema.
Un objeto JSON anidado como `datos02.json` no se convierte directamente a CSV.

Al convertir CSV a JSON, los valores se conservan como texto, tal como los lee
el módulo csv. Al convertir JSON a CSV, los valores anidados se guardan como
texto JSON dentro de la celda.
"""

import argparse
import csv
import json
from pathlib import Path
from typing import Any


def convertir_csv_a_json(ruta_csv: str | Path, ruta_json: str | Path) -> None:
    """Lee un CSV con cabecera y guarda sus filas como una lista de objetos JSON."""
    with open(ruta_csv, "r", newline="", encoding="utf-8-sig") as archivo_csv:
        lector = csv.DictReader(archivo_csv)
        columnas = lector.fieldnames

        if not columnas:
            raise ValueError("El CSV debe incluir una fila de cabecera.")
        if len(columnas) != len(set(columnas)):
            raise ValueError("La cabecera del CSV no puede tener columnas repetidas.")

        registros = list(lector)

    with open(ruta_json, "w", encoding="utf-8") as archivo_json:
        json.dump(registros, archivo_json, ensure_ascii=False, indent=2)
        archivo_json.write("\n")


def convertir_json_a_csv(ruta_json: str | Path, ruta_csv: str | Path) -> None:
    """Lee una lista JSON de objetos y guarda sus campos en un CSV."""
    with open(ruta_json, "r", encoding="utf-8-sig") as archivo_json:
        registros: Any = json.load(archivo_json)

    if not isinstance(registros, list):
        raise ValueError("El JSON debe contener una lista de objetos.")
    if any(not isinstance(registro, dict) for registro in registros):
        raise ValueError("Todos los elementos del JSON deben ser objetos.")

    if not registros:
        # Una lista vacía no contiene información para deducir la cabecera.
        Path(ruta_csv).write_text("", encoding="utf-8", newline="")
        return

    columnas = list(registros[0])
    if not columnas or any(not isinstance(columna, str) for columna in columnas):
        raise ValueError("Cada objeto JSON debe tener claves de texto.")

    columnas_esperadas = set(columnas)
    for numero, registro in enumerate(registros, start=1):
        if set(registro) != columnas_esperadas:
            raise ValueError(
                f"El objeto JSON número {numero} no tiene las mismas claves "
                "que el primero."
            )

    with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo_csv:
        escritor = csv.DictWriter(archivo_csv, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(
            {
                columna: _valor_para_csv(registro[columna])
                for columna in columnas
            }
            for registro in registros
        )


def _valor_para_csv(valor: Any) -> str:
    """Convierte un valor JSON en texto para almacenarlo en una celda CSV."""
    if valor is None:
        return ""
    if isinstance(valor, (dict, list)):
        return json.dumps(valor, ensure_ascii=False, separators=(",", ":"))
    if isinstance(valor, bool):
        return str(valor).lower()
    return str(valor)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convierte ficheros CSV y JSON en ambas direcciones."
    )
    parser.add_argument(
        "conversion",
        choices=("csv-a-json", "json-a-csv"),
        help="sentido de la conversión",
    )
    parser.add_argument("entrada", help="ruta del fichero de entrada")
    parser.add_argument("salida", help="ruta del fichero de salida")
    argumentos = parser.parse_args()

    if argumentos.conversion == "csv-a-json":
        convertir_csv_a_json(argumentos.entrada, argumentos.salida)
    else:
        convertir_json_a_csv(argumentos.entrada, argumentos.salida)

    print(f"Fichero creado: {argumentos.salida}")


if __name__ == "__main__":
    main()