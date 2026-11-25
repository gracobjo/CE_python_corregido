import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

API_URL = "https://api.restcountries.com/countries/v5"
RECURSOS_DIR = Path(__file__).resolve().parents[1] / "recursos"
RESPONSE_FIELDS = (
    "names.common,names.translations.spa.common,borders,cars.driving_side"
)


def descargar_paises_completos(api_key):
    paises = []
    offset = 0
    total = None

    while total is None or offset < total:
        response = requests.get(
            API_URL,
            params={"limit": 100, "offset": offset},
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=30,
        )
        response.raise_for_status()

        data = response.json().get("data", {})
        objetos = data.get("objects")
        meta = data.get("meta", {})
        if not isinstance(objetos, list) or not isinstance(meta.get("total"), int):
            raise ValueError("La respuesta de Rest Countries no contiene todos los países.")
        if not objetos and offset < meta["total"]:
            raise ValueError("La API no devolvió más países, aunque quedan resultados pendientes.")

        paises.extend(objetos)
        total = meta["total"]
        offset += len(objetos)

    if len(paises) != total:
        raise ValueError(
            f"La API indicó {total} países, pero se descargaron {len(paises)}."
        )

    RECURSOS_DIR.mkdir(parents=True, exist_ok=True)
    ruta_json = RECURSOS_DIR / "paises.json"
    with ruta_json.open("w", encoding="utf-8") as archivo:
        json.dump(paises, archivo, ensure_ascii=False, indent=2)

    print(f"Se descargaron {len(paises)} países en: {ruta_json}")


def obtener_paises_ue(api_key):
    response = requests.get(
        API_URL,
        params={
            "memberships.eu": "1",
            "limit": 100,
            "response_fields": RESPONSE_FIELDS,
        },
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=30,
    )
    response.raise_for_status()

    payload = response.json()
    countries = payload.get("data", {}).get("objects")
    if not isinstance(countries, list):
        raise ValueError("La respuesta de Rest Countries no contiene la lista de países.")

    paises = []
    for country in countries:
        names = country.get("names", {})
        spanish_name = names.get("translations", {}).get("spa", {}).get("common")
        if not spanish_name:
            raise ValueError(
                f"Falta el nombre en español del país {names.get('common', 'desconocido')}."
            )

        borders = country.get("borders", [])
        if not isinstance(borders, list):
            raise ValueError(f"El campo 'borders' no es válido para {spanish_name}.")

        cars = country.get("cars", {})
        driving_side = cars.get("driving_side") if isinstance(cars, dict) else None
        if driving_side not in ("left", "right"):
            raise ValueError(
                f"Falta el lado de conducción válido para {spanish_name}."
            )

        paises.append(
            {
                "nombre": spanish_name,
                "numero_fronteras": len(borders),
                "lado_conduccion": driving_side,
            }
        )

    return paises


def mostrar_listado(titulo, paises):
    print(f"\n{titulo}")
    print("-" * len(titulo))
    for pais in paises:
        print(f"{pais['nombre']}: {pais['numero_fronteras']} países fronterizos")


def mostrar_paises_conduccion_izquierda(paises):
    paises_izquierda = [
        pais for pais in paises if pais["lado_conduccion"] == "left"
    ]
    paises_izquierda.sort(key=lambda pais: pais["nombre"].casefold())

    titulo = "Países de la UE que conducen por la izquierda"
    print(f"\n{titulo}")
    print("-" * len(titulo))
    if paises_izquierda:
        for pais in paises_izquierda:
            print(pais["nombre"])
    else:
        print("No se encontraron países que conduzcan por la izquierda.")


def main():
    load_dotenv()
    api_key = os.getenv("RESTCOUNTRIES_API_KEY")
    if not api_key:
        raise SystemExit(
            "No se encontró RESTCOUNTRIES_API_KEY en el archivo .env."
        )

    descargar_paises_completos(api_key)

    paises = obtener_paises_ue(api_key)
    if not paises:
        raise ValueError("La API no devolvió países de la Unión Europea.")

    por_nombre = sorted(paises, key=lambda pais: pais["nombre"].casefold())
    por_numero_fronteras = sorted(
        paises,
        key=lambda pais: (
            pais["numero_fronteras"],
            pais["nombre"].casefold(),
        ),
    )

    mostrar_listado("Países de la UE por orden alfabético", por_nombre)
    mostrar_listado(
        "Países de la UE por número de países fronterizos (de menor a mayor)",
        por_numero_fronteras,
    )
    mostrar_paises_conduccion_izquierda(paises)


if __name__ == "__main__":
    main()