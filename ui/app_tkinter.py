import tkinter as tk
from tkinter import messagebox, ttk
from servicios.garaje_servicio import GarajeServicio


class AplicacionGaraje:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Básico de Gestión de Garaje")
        self.root.geometry("800x500")
        self.root.resizable(False, False)
        self.root.config(bg="#DCEEFF")

        self.servicio = GarajeServicio()

        # Estilo para Treeview
        estilo = ttk.Style()
        estilo.theme_use("default")

        estilo.configure(
            "Treeview",
            background="#FFFFFF",
            foreground="black",
            rowheight=28,
            fieldbackground="#FFFFFF",
            font=("Arial", 10)
        )

        estilo.configure(
            "Treeview.Heading",
            background="#1E3A5F",
            foreground="white",
            font=("Arial", 11, "bold")
        )

        estilo.map(
            "Treeview",
            background=[("selected", "#4A90E2")]
        )

        # Título
        titulo = tk.Label(
            root,
            text="Sistema Básico de Gestión de Garaje",
            font=("Arial", 18, "bold"),
            bg="#DCEEFF",
            fg="#1E3A5F"
        )
        titulo.pack(pady=15)

        # Frame principal
        frame_principal = tk.Frame(root, bg="#DCEEFF")
        frame_principal.pack(pady=10)

        # Formulario
        frame_formulario = tk.Frame(frame_principal, bg="#BFDFFF", bd=2, relief="groove")
        frame_formulario.grid(row=0, column=0, padx=20, pady=10, sticky="n")

        tk.Label(
            frame_formulario,
            text="Datos del vehículo",
            font=("Arial", 13, "bold"),
            bg="#BFDFFF",
            fg="#1E3A5F"
        ).grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(frame_formulario, text="Placa:", font=("Arial", 11), bg="#BFDFFF").grid(
            row=1, column=0, padx=10, pady=8, sticky="e"
        )
        self.entry_placa = tk.Entry(frame_formulario, width=25, font=("Arial", 11))
        self.entry_placa.grid(row=1, column=1, padx=10, pady=8)

        tk.Label(frame_formulario, text="Marca:", font=("Arial", 11), bg="#BFDFFF").grid(
            row=2, column=0, padx=10, pady=8, sticky="e"
        )
        self.entry_marca = tk.Entry(frame_formulario, width=25, font=("Arial", 11))
        self.entry_marca.grid(row=2, column=1, padx=10, pady=8)

        tk.Label(frame_formulario, text="Propietario:", font=("Arial", 11), bg="#BFDFFF").grid(
            row=3, column=0, padx=10, pady=8, sticky="e"
        )
        self.entry_propietario = tk.Entry(frame_formulario, width=25, font=("Arial", 11))
        self.entry_propietario.grid(row=3, column=1, padx=10, pady=8)

        # Botones
        frame_botones = tk.Frame(frame_formulario, bg="#BFDFFF")
        frame_botones.grid(row=4, column=0, columnspan=2, pady=15)

        btn_agregar = tk.Button(
            frame_botones,
            text="Agregar vehículo",
            width=18,
            height=2,
            bg="#28A745",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.agregar_vehiculo
        )
        btn_agregar.grid(row=0, column=0, padx=8)

        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar",
            width=18,
            height=2,
            bg="#FFC107",
            fg="black",
            font=("Arial", 10, "bold"),
            command=self.limpiar_campos
        )
        btn_limpiar.grid(row=0, column=1, padx=8)

        btn_eliminar = tk.Button(
            frame_botones,
            text="Eliminar vehículo",
            width=18,
            height=2,
            bg="#DC3545",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.eliminar_vehiculo
        )
        btn_eliminar.grid(row=0, column=2, padx=8)

        # Tabla
        frame_tabla = tk.Frame(frame_principal, bg="#DCEEFF")
        frame_tabla.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(
            frame_tabla,
            text="Vehículos registrados",
            font=("Arial", 13, "bold"),
            bg="#DCEEFF",
            fg="#1E3A5F"
        ).pack(pady=10)

        columnas = ("placa", "marca", "propietario")

        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=12)

        self.tabla.heading("placa", text="Placa")
        self.tabla.heading("marca", text="Marca")
        self.tabla.heading("propietario", text="Propietario")

        self.tabla.column("placa", width=120, anchor="center")
        self.tabla.column("marca", width=140, anchor="center")
        self.tabla.column("propietario", width=180, anchor="center")

        self.tabla.pack()

    def agregar_vehiculo(self):
        placa = self.entry_placa.get().strip()
        marca = self.entry_marca.get().strip()
        propietario = self.entry_propietario.get().strip()

        if placa == "" or marca == "" or propietario == "":
            messagebox.showwarning("Campos vacíos", "Por favor, complete todos los campos.")
            return

        agregado = self.servicio.agregar_vehiculo(placa, marca, propietario)

        if not agregado:
            messagebox.showerror("Placa repetida", "Ya existe un vehículo registrado con esa placa.")
            return

        self.actualizar_tabla()
        self.limpiar_campos()
        messagebox.showinfo("Éxito", "Vehículo agregado correctamente.")

    def limpiar_campos(self):
        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_propietario.delete(0, tk.END)

    def actualizar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for vehiculo in self.servicio.obtener_vehiculos():
            self.tabla.insert(
                "",
                tk.END,
                values=(vehiculo.placa, vehiculo.marca, vehiculo.propietario)
            )

    def eliminar_vehiculo(self):
        placa = self.entry_placa.get().strip()

        if placa == "":
            messagebox.showwarning("Campo vacío", "Ingrese la placa del vehículo que desea eliminar.")
            return

        eliminado = self.servicio.eliminar_vehiculo(placa)

        if eliminado:
            self.actualizar_tabla()
            self.limpiar_campos()
            messagebox.showinfo("Éxito", "Vehículo eliminado correctamente.")
        else:
            messagebox.showerror("No encontrado", "No existe un vehículo con esa placa.")