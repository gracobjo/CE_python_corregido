import math
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# Configuración de conexión a MySQL
CONFIG_DB = {
    "host": "localhost",
    "user": "root",
    "password": "1234",
    "database": "biblioteca",
    "charset": "utf8mb4"
}  #

LIMITE = 10  # Registros por página


class AppBiblioteca:
    def __init__(self, root):
        self.root = root
        self.root.title("Catálogo de Libros - Biblioteca")
        self.root.geometry("820x360")
        self.root.resizable(False, False)

        self.pagina_actual = 1
        self.total_registros = self.obtener_total_libros()
        self.total_paginas = max(1, math.ceil(self.total_registros / LIMITE))

        self.crear_interfaz()
        self.cargar_pagina()

    def obtener_total_libros(self):
        try:
            with mysql.connector.connect(**CONFIG_DB) as conexion:
                with conexion.cursor(prepared=True) as cursor:
                    cursor.execute("SELECT COUNT(*) FROM libros")
                    return cursor.fetchone()[0]
        except mysql.connector.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar a MySQL:\n{e}")
            return 0  #[cite: 3, 9, 10]

    def crear_interfaz(self):
        # --- Frame superior: Tabla Treeview ---
        frame_tabla = ttk.Frame(self.root, padding=10)
        frame_tabla.pack(fill=tk.BOTH, expand=True)

        columnas = ("id_libro", "isbn", "titulo", "autor", "anio", "disponibles")  #[cite: 3]
        self.tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=10)

        # Cabeceras
        self.tree.heading("id_libro", text="ID")
        self.tree.heading("isbn", text="ISBN")
        self.tree.heading("titulo", text="Título")
        self.tree.heading("autor", text="Autor")
        self.tree.heading("anio", text="Año")
        self.tree.heading("disponibles", text="Disponibles")

        # Ancho y alineación de columnas
        self.tree.column("id_libro", width=45, anchor=tk.CENTER)
        self.tree.column("isbn", width=135, anchor=tk.CENTER)
        self.tree.column("titulo", width=270, anchor=tk.W)
        self.tree.column("autor", width=190, anchor=tk.W)
        self.tree.column("anio", width=65, anchor=tk.CENTER)
        self.tree.column("disponibles", width=80, anchor=tk.CENTER)

        self.tree.pack(fill=tk.BOTH, expand=True)

        # --- Frame inferior: Controles de paginación (< y >) ---
        frame_paginacion = ttk.Frame(self.root, padding=(10, 0, 10, 15))
        frame_paginacion.pack()

        self.btn_anterior = ttk.Button(
            frame_paginacion, text="<", width=5, command=self.pagina_anterior
        )
        self.btn_anterior.grid(row=0, column=0, padx=10)

        self.lbl_pagina = ttk.Label(
            frame_paginacion, text="Página 1 de 1", font=("Segoe UI", 10, "bold")
        )
        self.lbl_pagina.grid(row=0, column=1, padx=15)

        self.btn_siguiente = ttk.Button(
            frame_paginacion, text=">", width=5, command=self.pagina_siguiente
        )
        self.btn_siguiente.grid(row=0, column=2, padx=10)

    def cargar_pagina(self):
        # 1. Limpiar las filas actuales del Treeview
        for item in self.tree.get_children():
            self.tree.delete(item)

        # 2. Calcular desplazamiento y consultar MySQL con LIMIT y OFFSET
        desplazamiento = (self.pagina_actual - 1) * LIMITE  #
        sql = """
            SELECT id_libro, isbn, titulo, autor, anio_publicacion, ejemplares_disponibles
            FROM libros
            ORDER BY id_libro ASC
            LIMIT %s OFFSET %s
        """  #[cite: 3, 10]

        try:
            with mysql.connector.connect(**CONFIG_DB) as conexion:
                with conexion.cursor(prepared=True) as cursor:
                    cursor.execute(sql, (LIMITE, desplazamiento))
                    filas = cursor.fetchall()

                    for fila in filas:
                        self.tree.insert("", tk.END, values=fila)
        except mysql.connector.Error as e:
            messagebox.showerror("Error SQL", f"Error al cargar los datos:\n{e}")  #[cite: 10]

        # 3. Actualizar etiqueta y estado (habilitado/deshabilitado) de los botones < y >
        self.lbl_pagina.config(
            text=f"Página {self.pagina_actual} de {self.total_paginas}  ({self.total_registros} libros)"
        )
        self.btn_anterior.config(state=tk.NORMAL if self.pagina_actual > 1 else tk.DISABLED)
        self.btn_siguiente.config(
            state=tk.NORMAL if self.pagina_actual < self.total_paginas else tk.DISABLED
        )

    def pagina_anterior(self):
        if self.pagina_actual > 1:
            self.pagina_actual -= 1
            self.cargar_pagina()

    def pagina_siguiente(self):
        if self.pagina_actual < self.total_paginas:
            self.pagina_actual += 1
            self.cargar_pagina()


if __name__ == "__main__":
    ventana = tk.Tk()
    app = AppBiblioteca(ventana)
    ventana.mainloop()