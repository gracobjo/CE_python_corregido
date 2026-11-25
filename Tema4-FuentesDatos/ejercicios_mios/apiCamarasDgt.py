import requests

# 1) JSON: cámaras (lo más sencillo)
r = requests.get("https://www.dgt.es/.content/.assets/json/camaras.json", timeout=15)
r.raise_for_status()
camaras = r.json()["camaras"]
print(f"{len(camaras)} cámaras")
for c in [c for c in camaras if c["provincia"] == "28"][:5]:  # Madrid
    print(c["carretera"], "pk", c["pk"], "->", c["imagen"])