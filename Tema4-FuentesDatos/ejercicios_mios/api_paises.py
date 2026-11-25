import hmac
import json
import os
import re
from pathlib import Path
from typing import Any, Optional

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Response, Security, status
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, ConfigDict


load_dotenv(Path(__file__).resolve().parent / ".env")

TEMA4_DIR = Path(__file__).resolve().parents[1]
RECURSOS_DIR = TEMA4_DIR / "recursos"
RUTA_ORIGEN = RECURSOS_DIR / "paises.json"
RUTA_DATOS_API = Path(
    os.environ.get(
        "PAISES_API_DATA_FILE",
        str(RECURSOS_DIR / "paises_api.json"),
    )
)
PATRON_ALPHA_3 = re.compile(r"[A-Z]{3}")
METODOS_PERMITIDOS = "GET, HEAD, POST, PUT, PATCH, DELETE, OPTIONS"

app = FastAPI(
    title="API de países",
    description=(
        "API local basada en recursos/paises.json. "
        "Los métodos que modifican datos requieren X-API-Key."
    ),
    version="1.0.0",
)

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


class PaisEntrada(BaseModel):
    model_config = ConfigDict(extra="allow")

    codes: dict[str, Any]
    names: dict[str, Any]


def comprobar_api_key(
    api_key: Optional[str] = Security(api_key_header),
) -> None:
    clave_configurada = os.environ.get("PAISES_API_KEY")
    if not clave_configurada:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Configura la variable de entorno PAISES_API_KEY.",
        )
    if api_key is None or not hmac.compare_digest(api_key, clave_configurada):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Clave API ausente o incorrecta.",
        )


def cargar_paises() -> list[dict[str, Any]]:
    ruta_datos = RUTA_DATOS_API if RUTA_DATOS_API.is_file() else RUTA_ORIGEN
    with ruta_datos.open("r", encoding="utf-8") as archivo_json:
        paises = json.load(archivo_json)

    if not isinstance(paises, list) or any(
        not isinstance(pais, dict) for pais in paises
    ):
        raise RuntimeError(f"{ruta_datos} debe contener una lista de países.")
    return paises


def guardar_paises(paises: list[dict[str, Any]]) -> None:
    RUTA_DATOS_API.parent.mkdir(parents=True, exist_ok=True)
    ruta_temporal = RUTA_DATOS_API.with_name(f"{RUTA_DATOS_API.name}.tmp")
    with ruta_temporal.open("w", encoding="utf-8") as archivo_json:
        json.dump(paises, archivo_json, ensure_ascii=False, indent=2)
        archivo_json.write("\n")
    ruta_temporal.replace(RUTA_DATOS_API)


def normalizar_alpha_3(valor: Any) -> str:
    codigo = valor.strip().upper() if isinstance(valor, str) else ""
    if not PATRON_ALPHA_3.fullmatch(codigo):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="El código del país debe tener tres letras (alpha_3).",
        )
    return codigo


def obtener_codigo(pais: dict[str, Any]) -> Optional[str]:
    codigos = pais.get("codes")
    if not isinstance(codigos, dict):
        return None
    codigo = codigos.get("alpha_3")
    return codigo.upper() if isinstance(codigo, str) else None


def buscar_indice(paises: list[dict[str, Any]], alpha_3: str) -> int:
    for indice, pais in enumerate(paises):
        if obtener_codigo(pais) == alpha_3:
            return indice
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"No se encontró el país {alpha_3}.",
    )


def actualizar_recursivamente(
    original: dict[str, Any],
    cambios: dict[str, Any],
    alpha_3: str,
) -> None:
    for campo, valor in cambios.items():
        if campo == "codes":
            if not isinstance(valor, dict):
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail="El campo codes debe ser un objeto JSON.",
                )
            codigo_nuevo = normalizar_alpha_3(
                valor.get("alpha_3", alpha_3)
            )
            if codigo_nuevo != alpha_3:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail="No se puede cambiar el alpha_3 de un país.",
                )

        valor_original = original.get(campo)
        if isinstance(valor_original, dict) and isinstance(valor, dict):
            actualizar_recursivamente(valor_original, valor, alpha_3)
        elif valor is None:
            original.pop(campo, None)
        else:
            original[campo] = valor


@app.get("/paises", tags=["Países"], summary="Listar todos los países")
def listar_paises() -> list[dict[str, Any]]:
    return cargar_paises()


@app.head("/paises", tags=["Países"], summary="Consultar cabeceras de la lista")
def cabeceras_paises() -> Response:
    paises = cargar_paises()
    return Response(
        status_code=status.HTTP_200_OK,
        headers={"X-Total-Paises": str(len(paises))},
    )


@app.options(
    "/paises",
    tags=["Países"],
    summary="Consultar métodos permitidos para la lista",
)
def opciones_paises() -> Response:
    return Response(
        status_code=status.HTTP_204_NO_CONTENT,
        headers={"Allow": METODOS_PERMITIDOS},
    )


@app.get(
    "/paises/{alpha_3}",
    tags=["Países"],
    summary="Obtener un país por su código alpha_3",
)
def obtener_pais(alpha_3: str) -> dict[str, Any]:
    codigo = normalizar_alpha_3(alpha_3)
    paises = cargar_paises()
    return paises[buscar_indice(paises, codigo)]


@app.head(
    "/paises/{alpha_3}",
    tags=["Países"],
    summary="Consultar cabeceras de un país",
)
def cabeceras_pais(alpha_3: str) -> Response:
    codigo = normalizar_alpha_3(alpha_3)
    paises = cargar_paises()
    pais = paises[buscar_indice(paises, codigo)]
    return Response(
        status_code=status.HTTP_200_OK,
        headers={"X-Alpha-3": codigo, "Content-Location": f"/paises/{codigo}"},
    )


@app.options(
    "/paises/{alpha_3}",
    tags=["Países"],
    summary="Consultar métodos permitidos para un país",
)
def opciones_pais(alpha_3: str) -> Response:
    normalizar_alpha_3(alpha_3)
    return Response(
        status_code=status.HTTP_204_NO_CONTENT,
        headers={"Allow": METODOS_PERMITIDOS},
    )


@app.post(
    "/paises",
    tags=["Países"],
    status_code=status.HTTP_201_CREATED,
    summary="Crear un país",
    dependencies=[Depends(comprobar_api_key)],
)
def crear_pais(pais_entrada: PaisEntrada) -> dict[str, Any]:
    pais = pais_entrada.model_dump()
    codigo = normalizar_alpha_3(pais.get("codes", {}).get("alpha_3"))
    pais["codes"]["alpha_3"] = codigo

    paises = cargar_paises()
    if any(obtener_codigo(pais_existente) == codigo for pais_existente in paises):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Ya existe un país con el código {codigo}.",
        )

    paises.append(pais)
    guardar_paises(paises)
    return pais


@app.put(
    "/paises/{alpha_3}",
    tags=["Países"],
    summary="Reemplazar un país",
    dependencies=[Depends(comprobar_api_key)],
)
def reemplazar_pais(
    alpha_3: str,
    pais_entrada: PaisEntrada,
) -> dict[str, Any]:
    codigo = normalizar_alpha_3(alpha_3)
    pais = pais_entrada.model_dump()
    codigo_cuerpo = normalizar_alpha_3(pais.get("codes", {}).get("alpha_3"))
    if codigo_cuerpo != codigo:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="El alpha_3 del cuerpo debe coincidir con el de la URL.",
        )

    paises = cargar_paises()
    indice = buscar_indice(paises, codigo)
    paises[indice] = pais
    guardar_paises(paises)
    return pais


@app.patch(
    "/paises/{alpha_3}",
    tags=["Países"],
    summary="Actualizar parcialmente un país",
    dependencies=[Depends(comprobar_api_key)],
)
def actualizar_pais(
    alpha_3: str,
    cambios: dict[str, Any],
) -> dict[str, Any]:
    codigo = normalizar_alpha_3(alpha_3)
    if not cambios:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="El cuerpo del PATCH no puede estar vacío.",
        )

    paises = cargar_paises()
    indice = buscar_indice(paises, codigo)
    actualizar_recursivamente(paises[indice], cambios, codigo)
    guardar_paises(paises)
    return paises[indice]


@app.delete(
    "/paises/{alpha_3}",
    tags=["Países"],
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un país",
    dependencies=[Depends(comprobar_api_key)],
)
def eliminar_pais(alpha_3: str) -> Response:
    codigo = normalizar_alpha_3(alpha_3)
    paises = cargar_paises()
    indice = buscar_indice(paises, codigo)
    paises.pop(indice)
    guardar_paises(paises)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
