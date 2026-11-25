import csv
import json
from pathlib import Path


RECURSOS_DIR = Path(__file__).resolve().parent / "recursos"
RUTA_JSON = RECURSOS_DIR / "paises.json"
RUTA_CSV = RECURSOS_DIR / "consultasPaises.csv"
ORGANIZACIONES = {
    "african_union": "Unión Africana",
    "arab_league": "Liga Árabe",
    "asean": "ASEAN",
    "brics": "BRICS",
    "commonwealth": "Mancomunidad de Naciones",
    "eu": "Unión Europea",
    "eurozone": "Zona Euro",
    "g20": "G20",
    "g7": "G7",
    "nato": "OTAN",
    "oecd": "OCDE",
    "opec": "OPEP",
    "schengen": "Espacio Schengen",
    "un": "ONU",
}
COLUMNAS = (
    "codigo",
    "nombre",
    "capital",
    "idiomas_oficiales",
    "poblacion",
    "bandera_png",
    "region",
    "organizaciones",
    "numero_zonas_horarias",
)


def texto_lista(valores, clave=None):
    if not isinstance(valores, list):
        return ""

    textos = []
    for valor in valores:
        texto = valor.get(clave) if isinstance(valor, dict) and clave else valor
        if texto:
            textos.append(str(texto))
    return ", ".join(textos)


def crear_fila(pais):
    nombres = pais.get("names", {})
    nombre = nombres.get("translations", {}).get("spa", {}).get("common")
    if not nombre:
        nombre = nombres.get("common", "")

    capitales = texto_lista(pais.get("capitals", []), "name")
    idiomas = texto_lista(pais.get("languages", []), "name")
    region = pais.get("region", "")
    if isinstance(region, list):
        region = texto_lista(region)

    membresias = pais.get("memberships", {})
    organizaciones = ", ".join(
        ORGANIZACIONES.get(codigo, codigo)
        for codigo, pertenece in membresias.items()
        if pertenece is True
    )

    zonas_horarias = pais.get("timezones", [])
    numero_zonas = str(len(zonas_horarias)) if len(zonas_horarias) > 1 else ""

    return {
        "codigo": pais.get("codes", {}).get("alpha_3", ""),
        "nombre": nombre,
        "capital": capitales,
        "idiomas_oficiales": idiomas,
        "poblacion": pais.get("population", ""),
        "bandera_png": pais.get("flag", {}).get("url_png", ""),
        "region": region,
        "organizaciones": organizaciones,
        "numero_zonas_horarias": numero_zonas,
    }


def crear_csv():
    with RUTA_JSON.open("r", encoding="utf-8") as archivo_json:
        paises = json.load(archivo_json)

    if not isinstance(paises, list) or any(
        not isinstance(pais, dict) for pais in paises
    ):
        raise ValueError("paises.json debe contener una lista de países.")

    paises.sort(key=lambda pais: pais.get("codes", {}).get("alpha_3", ""))

    with RUTA_CSV.open("w", newline="", encoding="utf-8") as archivo_csv:
        escritor = csv.DictWriter(
            archivo_csv,
            fieldnames=COLUMNAS,
            delimiter=";",
        )
        escritor.writeheader()

        for pais in paises:
            escritor.writerow(crear_fila(pais))

    print(f"CSV creado: {RUTA_CSV} ({len(paises)} países)")


if __name__ == "__main__":
    crear_csv()
