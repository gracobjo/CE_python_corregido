import csv
import json
import statistics

from consultasPaises import COLUMNAS, RECURSOS_DIR, RUTA_JSON, crear_fila


RUTA_CSV = RECURSOS_DIR / "idiomaEsp.csv"


def incluye_espanol(pais):
    idiomas = pais.get("languages", [])
    return any(
        idioma.get("iso639_1") == "es" or idioma.get("iso639_3") == "spa"
        for idioma in idiomas
        if isinstance(idioma, dict)
    )


def main():
    with RUTA_JSON.open("r", encoding="utf-8") as archivo_json:
        paises = json.load(archivo_json)

    if not isinstance(paises, list) or any(
        not isinstance(pais, dict) for pais in paises
    ):
        raise ValueError("paises.json debe contener una lista de países.")

    paises_espanol = sorted(
        (pais for pais in paises if incluye_espanol(pais)),
        key=lambda pais: pais.get("codes", {}).get("alpha_3", ""),
    )
    poblaciones = [
        pais["population"]
        for pais in paises
        if isinstance(pais.get("population"), (int, float))
        and not isinstance(pais.get("population"), bool)
    ]
    if not poblaciones:
        raise ValueError(
            "paises.json no contiene datos de población para calcular la media."
        )

    with RUTA_CSV.open("w", newline="", encoding="utf-8") as archivo_csv:
        escritor = csv.DictWriter(
            archivo_csv,
            fieldnames=COLUMNAS,
            delimiter=";",
        )
        escritor.writeheader()
        escritor.writerows(crear_fila(pais) for pais in paises_espanol)

    media_poblacion = statistics.mean(poblaciones)
    print(f"CSV creado: {RUTA_CSV} ({len(paises_espanol)} países)")
    print(
        "Media de población de todos los países de paises.json: "
        f"{media_poblacion:.2f} habitantes "
        f"(calculada con {len(poblaciones)} países con dato)"
    )


if __name__ == "__main__":
    main()