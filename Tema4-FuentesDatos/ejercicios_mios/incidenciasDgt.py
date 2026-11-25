import requests
import xml.etree.ElementTree as ET
import json

URL = "https://nap.dgt.es/datex2/v3/dgt/SituationPublication/datex2_v37.xml"
root = ET.fromstring(requests.get(URL, timeout=30).content)

def texto(elem, ruta):
    """Devuelve el texto de una etiqueta o None si no existe."""
    e = elem.find(ruta)
    return e.text if e is not None else None

XSI = "{http://www.w3.org/2001/XMLSchema-instance}type"
lista = []
for sit in root.findall(".//{*}situation"):          # cada <situation> = 1 incidencia
    for rec in sit.findall("{*}situationRecord"):    # puede tener varios registros (p.ej. uno por sentido)
        detalle = rec.find(".//{*}detailedCauseType")
        lista.append({
            "tipo":      rec.attrib.get(XSI, "").split(":")[-1],
            "causa":     texto(rec, ".//{*}causeType"),
            "detalle":   list(detalle)[0].text if detalle is not None and len(detalle) else None,
            "carretera": texto(rec, ".//{*}roadName"),
            "provincia": texto(rec, ".//{*}province"),
            "municipio": texto(rec, ".//{*}municipality"),
            "pk":        texto(rec, ".//{*}kilometerPoint"),
            "lat":       texto(rec, ".//{*}latitude"),
            "lon":       texto(rec, ".//{*}longitude"),
            "inicio":    texto(rec, ".//{*}overallStartTime"),
            "impacto":   texto(rec, ".//{*}impactOnTraffic"),
        })

print(f"{len(lista)} registros de incidencia\n")
for i in lista:
    print(f"{i['carretera']:>8} pk {str(i['pk']):>7} | {i['provincia']} ({i['municipio']}) "
          f"| {i['causa']}/{i['detalle']} | inicio {i['inicio']}")

# Opcional: guardarlas para abrirlas con calma o usarlas en otro script
with open("incidencias_dgt.json", "w", encoding="utf-8") as f:
    json.dump(lista, f, ensure_ascii=False, indent=2)