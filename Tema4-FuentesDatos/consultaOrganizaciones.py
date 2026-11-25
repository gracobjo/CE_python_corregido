import json
import unicodedata

from consultasPaises import ORGANIZACIONES, RUTA_JSON


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto)
    return "".join(
        caracter
        for caracter in texto
        if not unicodedata.combining(caracter)
    ).casefold()


def cargar_paises():
    with RUTA_JSON.open("r", encoding="utf-8") as archivo_json:
        paises = json.load(archivo_json)

    if not isinstance(paises, list) or any(
        not isinstance(pais, dict) for pais in paises
    ):
        raise ValueError("paises.json debe contener una lista de países.")

    return paises


def nombre_es(pais):
    nombres = pais.get("names", {})
    return (
        nombres.get("translations", {}).get("spa", {}).get("common")
        or nombres.get("common", "Desconocido")
    )


def obtener_membresias(pais):
    membresias = pais.get("memberships", {})
    if not isinstance(membresias, dict):
        raise ValueError(
            f"El campo 'memberships' no es válido para {nombre_es(pais)}."
        )
    return frozenset(
        codigo for codigo, pertenece in membresias.items() if pertenece is True
    )


def buscar_pais(paises, nombre_consultado):
    nombre_normalizado = normalizar(nombre_consultado.strip())
    if not nombre_normalizado:
        raise ValueError("Debes indicar el nombre de un país.")

    coincidencias = []
    for pais in paises:
        nombres = pais.get("names", {})
        nombres_validos = {
            normalizar(nombres.get("common", "")),
            normalizar(
                nombres.get("translations", {}).get("spa", {}).get("common", "")
            ),
        }
        if nombre_normalizado in nombres_validos:
            coincidencias.append(pais)

    if not coincidencias:
        raise ValueError(f"No se encontró el país «{nombre_consultado}».")
    if len(coincidencias) > 1:
        nombres = ", ".join(sorted(nombre_es(pais) for pais in coincidencias))
        raise ValueError(
            f"«{nombre_consultado}» coincide con varios países: {nombres}."
        )
    return coincidencias[0]


def consultar_organizaciones(nombre_consultado, paises=None):
    if paises is None:
        paises = cargar_paises()

    pais_objetivo = buscar_pais(paises, nombre_consultado)
    membresias_objetivo = obtener_membresias(pais_objetivo)
    paises_coincidentes = [
        pais
        for pais in paises
        if pais is not pais_objetivo
        and obtener_membresias(pais) == membresias_objetivo
    ]
    paises_coincidentes.sort(key=lambda pais: normalizar(nombre_es(pais)))
    organizaciones = sorted(
        ORGANIZACIONES.get(codigo, codigo)
        for codigo in membresias_objetivo
    )

    return pais_objetivo, organizaciones, paises_coincidentes


def main():
    nombre_consultado = input("Introduce el nombre del país: ").strip()
    pais, organizaciones, paises_coincidentes = consultar_organizaciones(
        nombre_consultado
    )

    print(f"\nOrganizaciones de {nombre_es(pais)}:")
    if organizaciones:
        for organizacion in organizaciones:
            print(f"- {organizacion}")
    else:
        print("- No pertenece a ninguna organización.")

    print("\nPaíses con exactamente las mismas organizaciones:")
    if paises_coincidentes:
        for pais_coincidente in paises_coincidentes:
            print(f"- {nombre_es(pais_coincidente)}")
    else:
        print("- No hay otros países con el mismo conjunto.")


if __name__ == "__main__":
    main()
