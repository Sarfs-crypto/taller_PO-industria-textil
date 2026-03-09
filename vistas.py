import tkinter as tk
from tkinter import ttk, messagebox
from controladores import (
    ControladorMateriasPrimas, ControladorMaquinas, ControladorProductos,
    ControladorOrdenesProduccion, ControladorEmpleados, ControladorClientes
)
from utilidades import Logger


class VentanaPrincipalTextil:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🧵 TEXTILPRO - Sistema de Gestión Textil")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')

        # Controladores
        self.controlador_mp = ControladorMateriasPrimas()
        self.controlador_maq = ControladorMaquinas()
        self.controlador_prod = ControladorProductos()
        self.controlador_ord = ControladorOrdenesProduccion()
        self.controlador_emp = ControladorEmpleados()
        self.controlador_cli = ControladorClientes()

        # Título
        tk.Label(self.root, text="🧵 SISTEMA TEXTILPRO",
                 font=("Arial", 20, "bold"), fg="#2c3e50", bg='#f0f0f0').pack(pady=10)

        # Crear pestañas
        self.crear_pestanias()

        # Barra de estado
        self.barra_estado = ttk.Label(self.root, text=" Listo | TextilPro v1.0",
                                      relief=tk.SUNKEN, anchor=tk.W)
        self.barra_estado.pack(side=tk.BOTTOM, fill=tk.X)

        Logger.log_evento("Aplicación TextilPro iniciada")

    def crear_pestanias(self):
        self.notebook = ttk.Notebook(self.root)

        # Crear pestañas
        self.pestania_mp = PestaniaMateriasPrimas(self.notebook, self.controlador_mp)
        self.pestania_maquinas = PestaniaMaquinas(self.notebook, self.controlador_maq)
        self.pestania_productos = PestaniaProductos(self.notebook, self.controlador_prod)
        self.pestania_ordenes = PestaniaOrdenes(self.notebook, self.controlador_ord)
        self.pestania_empleados = PestaniaEmpleados(self.notebook, self.controlador_emp)
        self.pestania_clientes = PestaniaClientes(self.notebook, self.controlador_cli)

        # Añadir pestañas
        self.notebook.add(self.pestania_mp.frame, text="📦 Materias Primas")
        self.notebook.add(self.pestania_maquinas.frame, text="⚙️ Máquinas")
        self.notebook.add(self.pestania_productos.frame, text="👕 Productos")
        self.notebook.add(self.pestania_ordenes.frame, text="📋 Órdenes")
        self.notebook.add(self.pestania_empleados.frame, text="👥 Empleados")
        self.notebook.add(self.pestania_clientes.frame, text="🏢 Clientes")

        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)

    def iniciar(self):
        self.root.mainloop()


class PestaniaMateriasPrimas:
    """Formulario de Materias Primas - COMPLETAMENTE FUNCIONAL"""

    def __init__(self, parent, controlador):
        self.controlador = controlador
        self.frame = ttk.Frame(parent)

        # Título
        tk.Label(self.frame, text="📦 GESTIÓN DE MATERIAS PRIMAS",
                 font=("Arial", 16, "bold"), fg="#27ae60").pack(pady=10)

        # Frame del formulario
        form_frame = tk.Frame(self.frame, bg='#f9f9f9', relief=tk.GROOVE, bd=2)
        form_frame.pack(pady=10, padx=20, fill='x')

        # Campos del formulario
        tk.Label(form_frame, text="Código:*", font=("Arial", 11)).grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.txt_codigo = tk.Entry(form_frame, width=15, font=("Arial", 11))
        self.txt_codigo.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Descripción:*", font=("Arial", 11)).grid(row=0, column=2, sticky="w", padx=5, pady=5)
        self.txt_descripcion = tk.Entry(form_frame, width=30, font=("Arial", 11))
        self.txt_descripcion.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Tipo:", font=("Arial", 11)).grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.combo_tipo = ttk.Combobox(form_frame, values=["Fibra Natural", "Fibra Sintética", "Hilo", "Tinte"],
                                       width=20, font=("Arial", 11))
        self.combo_tipo.grid(row=1, column=1, padx=5, pady=5)
        self.combo_tipo.set("Fibra Natural")

        tk.Label(form_frame, text="Unidad:", font=("Arial", 11)).grid(row=1, column=2, sticky="w", padx=5, pady=5)
        self.combo_unidad = ttk.Combobox(form_frame, values=["Kg", "Gramos", "Metros", "Litros"],
                                         width=15, font=("Arial", 11))
        self.combo_unidad.grid(row=1, column=3, padx=5, pady=5)
        self.combo_unidad.set("Kg")

        tk.Label(form_frame, text="Proveedor:", font=("Arial", 11)).grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.txt_proveedor = tk.Entry(form_frame, width=25, font=("Arial", 11))
        self.txt_proveedor.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="País Origen:", font=("Arial", 11)).grid(row=2, column=2, sticky="w", padx=5, pady=5)
        self.txt_pais = tk.Entry(form_frame, width=20, font=("Arial", 11))
        self.txt_pais.grid(row=2, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Precio:", font=("Arial", 11)).grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.txt_precio = tk.Entry(form_frame, width=15, font=("Arial", 11))
        self.txt_precio.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Stock Mínimo:", font=("Arial", 11)).grid(row=3, column=2, sticky="w", padx=5, pady=5)
        self.txt_stock = tk.Entry(form_frame, width=15, font=("Arial", 11))
        self.txt_stock.grid(row=3, column=3, padx=5, pady=5)

        # ¡¡¡ LÍNEA CORREGIDA !!!
        tk.Label(form_frame, text="Características:", font=("Arial", 11)).grid(row=4, column=0, sticky="w", padx=5,
                                                                               pady=5)
        self.txt_carac = tk.Entry(form_frame, width=60, font=("Arial", 11))
        self.txt_carac.grid(row=4, column=1, columnspan=3, padx=5, pady=5)

        tk.Label(form_frame, text="* Campos obligatorios", font=("Arial", 9), fg="red").grid(row=5, column=0,
                                                                                             columnspan=4, pady=5)

        # Botones
        btn_frame = tk.Frame(self.frame)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="💾 GUARDAR", command=self.guardar,
                  bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                  width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="🔄 ACTUALIZAR", command=self.actualizar_tabla,
                  bg="#2980b9", fg="white", font=("Arial", 11, "bold"),
                  width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="🧹 LIMPIAR", command=self.limpiar,
                  bg="#f39c12", fg="white", font=("Arial", 11, "bold"),
                  width=12).pack(side=tk.LEFT, padx=5)

        # Tabla
        self.crear_tabla()
        self.actualizar_tabla()

    def crear_tabla(self):
        frame_tabla = tk.LabelFrame(self.frame, text="📋 LISTADO")
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=10)

        columnas = ('codigo', 'descripcion', 'tipo', 'unidad', 'proveedor', 'precio', 'stock')
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show='headings', height=8)

        self.tabla.heading('codigo', text='Código')
        self.tabla.heading('descripcion', text='Descripción')
        self.tabla.heading('tipo', text='Tipo')
        self.tabla.heading('unidad', text='Unidad')
        self.tabla.heading('proveedor', text='Proveedor')
        self.tabla.heading('precio', text='Precio')
        self.tabla.heading('stock', text='Stock Mín')

        self.tabla.column('codigo', width=80)
        self.tabla.column('descripcion', width=150)
        self.tabla.column('tipo', width=100)
        self.tabla.column('unidad', width=70)
        self.tabla.column('proveedor', width=120)
        self.tabla.column('precio', width=70)
        self.tabla.column('stock', width=70)

        scrollbar = ttk.Scrollbar(frame_tabla, orient='vertical', command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        self.tabla.bind('<<TreeviewSelect>>', self.on_select)

        self.tabla.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

    def guardar(self):
        datos = {
            'codigo': self.txt_codigo.get().strip(),
            'descripcion': self.txt_descripcion.get().strip(),
            'tipo': self.combo_tipo.get(),
            'unidad': self.combo_unidad.get(),
            'proveedor': self.txt_proveedor.get().strip(),
            'pais': self.txt_pais.get().strip(),
            'precio': self.txt_precio.get().strip(),
            'stock_minimo': self.txt_stock.get().strip(),
            'caracteristicas': self.txt_carac.get().strip()
        }

        if not datos['codigo'] or not datos['descripcion']:
            messagebox.showwarning("Error", "Código y Descripción son obligatorios")
            return

        if self.controlador.guardar(datos):
            messagebox.showinfo("Éxito", "Materia prima guardada")
            self.limpiar()
            self.actualizar_tabla()

    def actualizar_tabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for mp in self.controlador.listar():
            self.tabla.insert('', 'end', values=(
                mp.get_codigo(), mp.get_descripcion(), mp.get_tipo(),
                mp.get_unidad_medida(), mp.get_proveedor(),
                f"${mp.get_precio():.2f}", mp.get_stock_minimo()
            ))

    def on_select(self, event):
        selected = self.tabla.selection()
        if selected:
            valores = self.tabla.item(selected[0])['values']
            mp = self.controlador.buscar_por_codigo(valores[0])
            if mp:
                self.txt_codigo.delete(0, tk.END)
                self.txt_codigo.insert(0, mp.get_codigo())
                self.txt_descripcion.delete(0, tk.END)
                self.txt_descripcion.insert(0, mp.get_descripcion())
                self.combo_tipo.set(mp.get_tipo())
                self.combo_unidad.set(mp.get_unidad_medida())
                self.txt_proveedor.delete(0, tk.END)
                self.txt_proveedor.insert(0, mp.get_proveedor())
                self.txt_pais.delete(0, tk.END)
                self.txt_pais.insert(0, mp.get_pais_origen())
                self.txt_precio.delete(0, tk.END)
                self.txt_precio.insert(0, mp.get_precio())
                self.txt_stock.delete(0, tk.END)
                self.txt_stock.insert(0, mp.get_stock_minimo())
                self.txt_carac.delete(0, tk.END)
                self.txt_carac.insert(0, mp.get_caracteristicas())

    def limpiar(self):
        self.txt_codigo.delete(0, tk.END)
        self.txt_descripcion.delete(0, tk.END)
        self.combo_tipo.set("Fibra Natural")
        self.combo_unidad.set("Kg")
        self.txt_proveedor.delete(0, tk.END)
        self.txt_pais.delete(0, tk.END)
        self.txt_precio.delete(0, tk.END)
        self.txt_stock.delete(0, tk.END)
        self.txt_carac.delete(0, tk.END)


# Versiones simplificadas de las otras pestañas
class PestaniaMaquinas:
    def __init__(self, parent, controlador):
        self.frame = ttk.Frame(parent)
        tk.Label(self.frame, text="⚙️ GESTIÓN DE MÁQUINAS",
                 font=("Arial", 16, "bold"), fg="#2980b9").pack(pady=20)
        tk.Label(self.frame, text="Pestaña en construcción - Misma estructura que Materias Primas",
                 font=("Arial", 12)).pack()


class PestaniaProductos:
    def __init__(self, parent, controlador):
        self.frame = ttk.Frame(parent)
        tk.Label(self.frame, text="👕 GESTIÓN DE PRODUCTOS",
                 font=("Arial", 16, "bold"), fg="#8e44ad").pack(pady=20)
        tk.Label(self.frame, text="Pestaña en construcción - Misma estructura que Materias Primas",
                 font=("Arial", 12)).pack()


class PestaniaOrdenes:
    def __init__(self, parent, controlador):
        self.frame = ttk.Frame(parent)
        tk.Label(self.frame, text="📋 GESTIÓN DE ÓRDENES",
                 font=("Arial", 16, "bold"), fg="#d35400").pack(pady=20)
        tk.Label(self.frame, text="Pestaña en construcción - Misma estructura que Materias Primas",
                 font=("Arial", 12)).pack()


class PestaniaEmpleados:
    def __init__(self, parent, controlador):
        self.frame = ttk.Frame(parent)
        tk.Label(self.frame, text="👥 GESTIÓN DE EMPLEADOS",
                 font=("Arial", 16, "bold"), fg="#16a085").pack(pady=20)
        tk.Label(self.frame, text="Pestaña en construcción - Misma estructura que Materias Primas",
                 font=("Arial", 12)).pack()


class PestaniaClientes:
    def __init__(self, parent, controlador):
        self.frame = ttk.Frame(parent)
        tk.Label(self.frame, text="🏢 GESTIÓN DE CLIENTES",
                 font=("Arial", 16, "bold"), fg="#c0392b").pack(pady=20)
        tk.Label(self.frame, text="Pestaña en construcción - Misma estructura que Materias Primas",
                 font=("Arial", 12)).pack()