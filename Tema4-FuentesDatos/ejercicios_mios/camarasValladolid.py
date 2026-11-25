import requests
import xml.etree.ElementTree as ET
import folium

BASE = "https://www10.ava.es/infotrafico/"

# 1) Listado oficial de cámaras del Ayuntamiento (XML con nombre, calle y coordenadas)
root = ET.fromstring(requests.get(BASE + "rlt/xml/dataMap1.xml", timeout=20).content)
camaras = []
for c in root.findall(".//CAM"):
    camaras.append({
        "id":     c.get("name"),            # CAM01...
        "calle":  c.get("uname"),           # "Plaza de España"
        "lat":    float(c.get("lat")),
        "lng":    float(c.get("lng")),
        "img":    BASE + c.get("img"),      # JPEG en directo
        "activa": "on" in (c.get("icon") or ""),
    })

# 2) Plano centrado en la ciudad (centroide de las cámaras)
centro = [sum(c["lat"] for c in camaras) / len(camaras),
          sum(c["lng"] for c in camaras) / len(camaras)]
mapa = folium.Map(location=centro, zoom_start=13, tiles=None)
folium.TileLayer(
    tiles="https://tile.openstreetmap.de/{z}/{x}/{y}.png",
    attr='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    name="OpenStreetMap",
).add_to(mapa)

# 3) Un marcador por cámara, con la imagen EN DIRECTO dentro del popup
for c in camaras:
    html = f"""
    <b>{c['id']} – {c['calle']}</b><br>
    <img src="{c['img']}" width="340"
         onload="var i=this;setTimeout(function(){{if(i.isConnected){{i.src=i.src.split('?')[0]+'?t='+Date.now();}}}},60000);"
         onerror="this.replaceWith('⚠️ Cámara no disponible ahora mismo');"><br>
    <small>Imagen en directo · se refresca sola cada 60 s</small>
    """
    folium.Marker(
        location=[c["lat"], c["lng"]],
        tooltip=f"{c['id']} · {c['calle']}",          # al pasar el ratón
        popup=folium.Popup(html, max_width=380),      # al hacer clic
        icon=folium.Icon(color="blue" if c["activa"] else "red",
                         icon="camera", prefix="fa"),
    ).add_to(mapa)

# Título flotante
titulo = f"""
<div style="position:fixed;top:10px;left:50%;transform:translateX(-50%);z-index:9999;
     background:white;padding:8px 16px;border-radius:8px;box-shadow:0 1px 5px rgba(0,0,0,.3);
     font-family:sans-serif;font-size:14px;">
     📷 Cámaras de tráfico de Valladolid (Ayuntamiento) · {len(camaras)} cámaras
</div>
"""
mapa.get_root().html.add_child(folium.Element(titulo))

mapa.save("camaras_valladolid.html")
print(f"Mapa generado con {len(camaras)} cámaras -> camaras_valladolid.html")