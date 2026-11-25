import csv
import tkinter as tk
import tkinter.font as tkfont
from pathlib import Path
from tkinter import ttk

recursos = Path(__file__).resolve().parents[1] / "recursos"
ruta_entrada = recursos / "personas_100.csv"
ruta_salida = recursos / "personas_filtradas_with.csv"

filtro = {
    "edad": [20, 60],
    "ciudad": ["Valladolid", "Madrid", "Oviedo", "Barcelona", "Sevilla", "Zaragoza"]
}
edades = filtro["edad"]

if len(edades) > 2:
    raise ValueError("El filtro de edad debe tener 0, 1 o 2 valores.")

columnas = ["dni", "nombre", "edad", "ciudad", "telefono"]
registros_filtrados = []

with (
    open(ruta_entrada, "r", newline="", encoding="utf-8") as archivo,
    open(ruta_salida, "w", newline="", encoding="utf-8") as fsalida,
):
    lector = csv.DictReader(archivo)
    escritor = csv.DictWriter(fsalida, fieldnames=columnas)
    escritor.writeheader()

    for fila in lector:
        pasa_filtro = True
        edad = int(fila["edad"])

        if len(edades) == 1 and edad != edades[0]:
            pasa_filtro = False
        elif len(edades) == 2 and not edades[0] <= edad <= edades[1]:
            pasa_filtro = False

        if filtro["ciudad"] and fila["ciudad"] not in filtro["ciudad"]:
            pasa_filtro = False

        if pasa_filtro:
            escritor.writerow(fila)
            registros_filtrados.append(fila)

print(f"Fichero '{ruta_salida.name}' creado con {len(registros_filtrados)} registros.")
print(f"\nNúmero total de resultados: {len(registros_filtrados)}")
if registros_filtrados:
    registros_ordenados_terminal = sorted(
        registros_filtrados,
        key=lambda fila: (fila["ciudad"].casefold(), int(fila["edad"])),
    )
    for numero, fila in enumerate(registros_ordenados_terminal, start=1):
        print(
            f"{numero}. DNI: {fila['dni']} | Nombre: {fila['nombre']} | "
            f"Edad: {fila['edad']} | Ciudad: {fila['ciudad']} | "
            f"Teléfono: {fila['telefono']}"
        )
else:
    print("No se encontraron personas que cumplan los filtros.")

ventana = tk.Tk()
ventana.title("Personas filtradas")

marco = ttk.Frame(ventana, padding=10)
marco.pack(fill="both", expand=True)

ttk.Label(
    marco,
    text=f"Personas filtradas: {len(registros_filtrados)}",
).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))

tabla = ttk.Treeview(marco, columns=columnas, show="headings")
orden_ascendente = {columna: True for columna in columnas}


def ordenar_treeview(columna):
    filas = [
        (tabla.set(elemento, columna), elemento)
        for elemento in tabla.get_children("")
    ]
    if columna == "edad":
        filas.sort(
            key=lambda fila: int(fila[0]),
            reverse=not orden_ascendente[columna],
        )
    else:
        filas.sort(
            key=lambda fila: fila[0].casefold(),
            reverse=not orden_ascendente[columna],
        )

    for indice, (_, elemento) in enumerate(filas):
        tabla.move(elemento, "", indice)

    orden_ascendente[columna] = not orden_ascendente[columna]


fuente_treeview = tkfont.Font(root=ventana)
anchos_columnas = []

for columna, titulo in [
    ("dni", "DNI"),
    ("nombre", "Nombre"),
    ("edad", "Edad"),
    ("ciudad", "Ciudad"),
    ("telefono", "Teléfono"),
]:
    tabla.heading(
        columna,
        text=titulo,
        command=lambda col=columna: ordenar_treeview(col),
    )
    ancho = max(
        fuente_treeview.measure(valor)
        for valor in [titulo, *(fila[columna] for fila in registros_filtrados)]
    ) + 20
    tabla.column(columna, width=ancho, minwidth=ancho, stretch=False, anchor="w")
    anchos_columnas.append(ancho)

ancho_contenido = sum(anchos_columnas) + 45
ancho_pantalla = ventana.winfo_screenwidth() - 40
ventana.geometry(f"{min(ancho_contenido, ancho_pantalla)}x400")

for fila in registros_filtrados:
    tabla.insert("", "end", values=[fila[columna] for columna in columnas])

barra_vertical = ttk.Scrollbar(marco, orient="vertical", command=tabla.yview)
barra_horizontal = ttk.Scrollbar(marco, orient="horizontal", command=tabla.xview)
tabla.configure(
    yscrollcommand=barra_vertical.set,
    xscrollcommand=barra_horizontal.set,
)

tabla.grid(row=1, column=0, sticky="nsew")
barra_vertical.grid(row=1, column=1, sticky="ns")
barra_horizontal.grid(row=2, column=0, sticky="ew")
marco.rowconfigure(1, weight=1)
marco.columnconfigure(0, weight=1)

ventana.mainloop()
