
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

# Reutilizamos la función de cálculo del proyecto SIGEP
from main import porcentaje_cumplimiento


class InterfazSIGEP:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("SIGEP | Gestión de Ejecutado y Proyección")
        self.ventana.geometry("850x650")
        self.ventana.minsize(750, 550)
        self.ventana.configure(bg="#F1F5F9")

        self.registros = []

        self.crear_interfaz()

    def crear_interfaz(self):

        # Encabezado
        encabezado = tk.Frame(self.ventana, bg="#142D4E", height=100)
        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        tk.Label(
            encabezado,
            text="SIGEP",
            font=("Segoe UI", 24, "bold"),
            fg="white",
            bg="#142D4E"
        ).pack(anchor="w", padx=25, pady=(15, 0))

        tk.Label(
            encabezado,
            text="Sistema de Gestión de Ejecutado y Proyección Diaria",
            font=("Segoe UI", 10),
            fg="#CBD5E1",
            bg="#142D4E"
        ).pack(anchor="w", padx=27)

        # Formulario
        formulario = tk.LabelFrame(
            self.ventana,
            text=" Registro de resultados ",
            font=("Segoe UI", 11, "bold"),
            bg="white",
            fg="#142D4E",
            padx=20,
            pady=15
        )
        formulario.pack(fill="x", padx=25, pady=20)

        self.colaborador = self.crear_campo(
            formulario, "Colaborador", 0, 0
        )
        self.ejecutado = self.crear_campo(
            formulario, "Monto ejecutado (S/)", 0, 1
        )
        self.proyectado = self.crear_campo(
            formulario, "Monto proyectado (S/)", 1, 0
        )
        self.operaciones = self.crear_campo(
            formulario, "Número de operaciones", 1, 1
        )

        tk.Button(
            formulario,
            text="CALCULAR Y REGISTRAR",
            command=self.registrar,
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=15,
            pady=10,
            cursor="hand2"
        ).grid(row=2, column=0, columnspan=2, sticky="ew", pady=18)

        # Resultado
        self.resultado = tk.Label(
            self.ventana,
            text="Ingresa los datos para calcular el cumplimiento.",
            font=("Segoe UI", 11, "bold"),
            bg="#E0F2FE",
            fg="#075985",
            pady=15
        )
        self.resultado.pack(fill="x", padx=25, pady=(0, 15))

        # Tabla
        tk.Label(
            self.ventana,
            text="Historial de registros",
            font=("Segoe UI", 13, "bold"),
            bg="#F1F5F9",
            fg="#142D4E"
        ).pack(anchor="w", padx=25, pady=(5, 8))

        columnas = ("colaborador", "ejecutado", "proyectado",
                    "cumplimiento", "estado")

        self.tabla = ttk.Treeview(
            self.ventana,
            columns=columnas,
            show="headings",
            height=8
        )

        titulos = {
            "colaborador": "Colaborador",
            "ejecutado": "Ejecutado",
            "proyectado": "Proyectado",
            "cumplimiento": "Cumplimiento",
            "estado": "Estado"
        }

        anchos = {
            "colaborador": 180,
            "ejecutado": 130,
            "proyectado": 130,
            "cumplimiento": 120,
            "estado": 120
        }

        for columna in columnas:
            self.tabla.heading(columna, text=titulos[columna])
            self.tabla.column(
                columna,
                width=anchos[columna],
                anchor="center"
            )

        self.tabla.pack(fill="both", expand=True, padx=25, pady=5)

        # Resumen
        self.resumen = tk.Label(
            self.ventana,
            text="Total ejecutado: S/ 0.00  |  Total proyectado: S/ 0.00",
            font=("Segoe UI", 11, "bold"),
            bg="#142D4E",
            fg="white",
            pady=15
        )
        self.resumen.pack(fill="x", side="bottom")

    def crear_campo(self, padre, etiqueta, fila, columna):

        contenedor = tk.Frame(padre, bg="white")
        contenedor.grid(
            row=fila,
            column=columna,
            sticky="ew",
            padx=10,
            pady=8
        )

        padre.grid_columnconfigure(columna, weight=1)

        tk.Label(
            contenedor,
            text=etiqueta,
            font=("Segoe UI", 9, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w")

        entrada = ttk.Entry(contenedor, font=("Segoe UI", 10))
        entrada.pack(fill="x", pady=5)

        return entrada

    def registrar(self):

        nombre = self.colaborador.get().strip()

        try:
            ejecutado = float(self.ejecutado.get())
            proyectado = float(self.proyectado.get())
            operaciones = int(self.operaciones.get())

            if not nombre:
                raise ValueError("Ingresa el nombre del colaborador.")

            if ejecutado < 0 or proyectado < 0 or operaciones < 0:
                raise ValueError("Los valores no pueden ser negativos.")

            cumplimiento = porcentaje_cumplimiento(
                ejecutado, proyectado
            )

            estado = "Cumplida" if ejecutado >= proyectado else "Pendiente"

            registro = {
                "colaborador": nombre,
                "ejecutado": ejecutado,
                "proyectado": proyectado,
                "operaciones": operaciones,
                "cumplimiento": cumplimiento,
                "estado": estado
            }

            self.registros.append(registro)

            self.tabla.insert(
                "",
                "end",
                values=(
                    nombre,
                    f"S/ {ejecutado:,.2f}",
                    f"S/ {proyectado:,.2f}",
                    f"{cumplimiento:.2f}%",
                    estado
                )
            )

            self.resultado.config(
                text=f"{nombre}: {cumplimiento:.2f}% de cumplimiento - {estado}",
                bg="#DCFCE7" if estado == "Cumplida" else "#FEF3C7",
                fg="#166534" if estado == "Cumplida" else "#92400E"
            )

            self.actualizar_resumen()
            self.limpiar_campos()

        except ValueError as error:
            messagebox.showwarning("Revisar datos", str(error))

    def actualizar_resumen(self):

        total_ejecutado = sum(
            r["ejecutado"] for r in self.registros
        )

        total_proyectado = sum(
            r["proyectado"] for r in self.registros
        )

        self.resumen.config(
            text=(
                f"Total ejecutado: S/ {total_ejecutado:,.2f}"
                f"   |   Total proyectado: S/ {total_proyectado:,.2f}"
            )
        )

    def limpiar_campos(self):

        self.colaborador.delete(0, tk.END)
        self.ejecutado.delete(0, tk.END)
        self.proyectado.delete(0, tk.END)
        self.operaciones.delete(0, tk.END)
        self.colaborador.focus()


if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = InterfazSIGEP(ventana)
    ventana.mainloop()
