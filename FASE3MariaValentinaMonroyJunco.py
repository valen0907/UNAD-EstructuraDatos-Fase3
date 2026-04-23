import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
from datetime import datetime
from abc import ABC, abstractmethod
from tkcalendar import DateEntry

class EntidadSalud(ABC):
    """Clase abstracta para definir la estructura base de un afiliado."""
    @abstractmethod
    def calcular_tarifa(self):
        pass

class EstructuraDatosAfiliado(EntidadSalud):
    """Clase que representa al Afiliado y su lógica de negocio."""
    def __init__(self, t_id, n_id, nombre, ingresos, servicio, modalidad, fecha):
        self.t_id = t_id
        self.n_id = n_id
        self.nombre = nombre
        self.ingresos = float(ingresos)
        self.servicio = servicio
        self.modalidad = modalidad
        self.fecha = fecha
        self.tarifa = self.calcular_tarifa()

    def calcular_tarifa(self):
        """Calcula la tarifa del afiliado según su modalidad y niveles de ingresos."""
        base = 0
        ing = self.ingresos

        if self.modalidad == "Empleado":
            if ing <= 2000000:
                base = 45000
            elif ing <= 3000000:
                base = 60000
            elif ing <= 4000000:
                base = 75000
            elif ing <= 5000000:
                base = 90000
            else:
                base = 150000
        else:
            if ing <= 2000000:
                base = 10000
            elif ing <= 3000000:
                base = 20000
            elif ing <= 4000000:
                base = 30000
            elif ing <= 5000000:
                base = 40000
            else:
                base = 80000

        servicios_extra = {
            "Ingreso a parque": 2500,
            "Curso de formación": 7500,
            "Paquete de viaje": 10000,
            "Medicina preventiva": ing * 0.10
        }

        extra = servicios_extra.get(self.servicio, 0)
        return base + extra

class AplicacionCompensandote:
    """Clase principal de la aplicación, maneja la interfaz y la lógica de interacción."""
    def __init__(self, root):
        """Inicializa la aplicación y muestra la pantalla de login."""
        self.root = root
        self.root.title("Compensándote")

        self.pila = []
        self.cola = deque()
        self.lista = []

        self.mostrar_login()

    def limpiar_pantalla(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def mostrar_acerca_de(self):
        """Muestra el cuadro de diálogo Acerca de con información del estudiante."""
        messagebox.showinfo(
            "Información",
            "Caja Compensándote\n"
            "Desarrollo de aplicación - Python Tkinter\n"
            "Estudiante: Maria Valentina Monroy Junco\n"
            "Grupo: 271"
        )

    def mostrar_login(self):
        """Muestra la pantalla de login para acceder a la aplicación."""
        self.root.geometry("400x250")
        self.limpiar_pantalla()

        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        menu_opciones = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Acerca de", menu=menu_opciones)
        menu_opciones.add_command(label="Información", command=self.mostrar_acerca_de)

        frame = ttk.Frame(self.root, padding="20")
        frame.pack(expand=True)

        ttk.Label(frame, text="FORMULARIO DE INICIO DE SESIÓN",
                  font=("Arial", 11, "bold")).pack(pady=10)

        ttk.Label(frame, text="* Clave:").pack(anchor="w", padx=20)
        self.ent_pass = ttk.Entry(frame, show="*", width=30)
        self.ent_pass.pack(pady=5, padx=20)

        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=15)

        ttk.Button(btn_frame, text="Ingresar", command=self.validar_acceso).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Salir", command=self.root.quit).pack(side="left", padx=5)

    def validar_acceso(self):
        """Valida la contraseña ingresada para acceder a la aplicación."""
        if self.ent_pass.get() == "Caja":
            self.mostrar_formulario()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta. Intente nuevamente.")

    def validar_solo_numeros(self, texto):
        """Valida que el texto contenga solo números."""
        return texto.isdigit() or texto == ""

    def validar_solo_letras(self, texto):
        """Valida que el texto contenga solo letras y espacios."""
        return all(c.isalpha() or c.isspace() for c in texto) or texto == ""

    def calcular_tarifa_evento(self, *args):
        """Calcula la tarifa cuando cambian los valores de ingresos, servicio o modalidad."""
        try:
            ingresos_text = self.ent_ing.get()
            if not ingresos_text or not ingresos_text.isdigit():
                self.ent_tarifa.config(state="normal")
                self.ent_tarifa.delete(0, tk.END)
                self.ent_tarifa.config(state="readonly")
                return

            ingresos = float(ingresos_text)
            servicio = self.cb_ser.get()
            modalidad = self.var_mod.get()

            temp = EstructuraDatosAfiliado("CC", "0", "temp", ingresos, servicio, modalidad, "01/01/2026")

            self.ent_tarifa.config(state="normal")
            self.ent_tarifa.delete(0, tk.END)
            self.ent_tarifa.insert(0, f"${temp.tarifa:,.0f}")
            self.ent_tarifa.config(state="readonly")
        except:
            pass

    def mostrar_formulario(self):
        self.root.geometry("1000x700")
        self.limpiar_pantalla()

        titulo = ttk.Label(self.root, text="Caja Compensándote - Control de Afiliados",
                          font=("Arial", 12, "bold"))
        titulo.pack(pady=10)

        reg_frame = ttk.LabelFrame(self.root, text=" REGISTRO DE AFILIADOS ", padding=15)
        reg_frame.pack(fill="x", padx=10, pady=5)

        vcmd_numeros = (self.root.register(self.validar_solo_numeros), '%P')
        vcmd_letras = (self.root.register(self.validar_solo_letras), '%P')

        ttk.Label(reg_frame, text="* Tipo de estructura:").grid(row=0, column=0, sticky="w", pady=3)
        self.cb_est = ttk.Combobox(reg_frame, values=["Pila", "Cola", "Lista"],
                                    state="readonly", width=18)
        self.cb_est.grid(row=0, column=1, padx=5, pady=3, sticky="w")
        self.cb_est.set("Pila")
        self.cb_est.bind("<<ComboboxSelected>>", lambda e: self.actualizar_tabla())

        ttk.Label(reg_frame, text="* Tipo de identificación:").grid(row=1, column=0, sticky="w", pady=3)
        self.cb_tipo_id = ttk.Combobox(reg_frame, values=["CC", "CE", "NUIP", "PAS"],
                                        state="readonly", width=18)
        self.cb_tipo_id.grid(row=1, column=1, padx=5, pady=3, sticky="w")
        self.cb_tipo_id.set("CC")

        ttk.Label(reg_frame, text="* Nro. de identificación:").grid(row=2, column=0, sticky="w", pady=3)
        self.ent_id = ttk.Entry(reg_frame, width=20, validate="key", validatecommand=vcmd_numeros)
        self.ent_id.grid(row=2, column=1, padx=5, pady=3, sticky="w")

        ttk.Label(reg_frame, text="* Nombre completo:").grid(row=3, column=0, sticky="w", pady=3)
        self.ent_nom = ttk.Entry(reg_frame, width=20, validate="key", validatecommand=vcmd_letras)
        self.ent_nom.grid(row=3, column=1, padx=5, pady=3, sticky="w")

        ttk.Label(reg_frame, text="* Ingresos actuales:").grid(row=4, column=0, sticky="w", pady=3)
        self.ent_ing = ttk.Entry(reg_frame, width=20, validate="key", validatecommand=vcmd_numeros)
        self.ent_ing.grid(row=4, column=1, padx=5, pady=3, sticky="w")
        self.ent_ing.bind("<KeyRelease>", self.calcular_tarifa_evento)

        ttk.Label(reg_frame, text="* Servicio deseado:").grid(row=0, column=2, sticky="w", pady=3, padx=(30,5))
        self.cb_ser = ttk.Combobox(reg_frame, values=[
            "Subsidio desempleo",
            "Ingreso a parque",
            "Curso de formación",
            "Paquete de viaje",
            "Medicina preventiva"
        ], state="readonly", width=22)
        self.cb_ser.grid(row=0, column=3, pady=3, sticky="w")
        self.cb_ser.set("Subsidio desempleo")
        self.cb_ser.bind("<<ComboboxSelected>>", self.calcular_tarifa_evento)

        ttk.Label(reg_frame, text="* Modalidad de empleo:").grid(row=1, column=2, sticky="w", pady=3, padx=(30,5))
        self.var_mod = tk.StringVar(value="Empleado")
        frame_radio = ttk.Frame(reg_frame)
        frame_radio.grid(row=1, column=3, sticky="w", pady=3)
        ttk.Radiobutton(frame_radio, text="Empleado", variable=self.var_mod,
                       value="Empleado", command=self.calcular_tarifa_evento).pack(side="left", padx=5)
        ttk.Radiobutton(frame_radio, text="Independiente", variable=self.var_mod,
                       value="Independiente", command=self.calcular_tarifa_evento).pack(side="left", padx=5)

        ttk.Label(reg_frame, text="Tarifa de afiliación ($):").grid(row=2, column=2, sticky="w", pady=3, padx=(30,5))
        self.ent_tarifa = ttk.Entry(reg_frame, width=24, state="readonly")
        self.ent_tarifa.grid(row=2, column=3, pady=3, sticky="w")

        ttk.Label(reg_frame, text="* Fecha de afiliación:").grid(row=3, column=2, sticky="w", pady=3, padx=(30,5))
        self.date_afiliacion = DateEntry(reg_frame, width=21, background='darkblue',
                                         foreground='white', borderwidth=2,
                                         date_pattern='dd/mm/yyyy')
        self.date_afiliacion.grid(row=3, column=3, pady=3, sticky="w")

        btn_reg_frame = ttk.Frame(reg_frame)
        btn_reg_frame.grid(row=5, column=0, columnspan=4, pady=15)
        ttk.Button(btn_reg_frame, text="Registrar", command=self.registrar).pack(side="left", padx=5)
        ttk.Button(btn_reg_frame, text="Limpiar", command=self.limpiar_campos).pack(side="left", padx=5)

        datos_frame = ttk.LabelFrame(self.root, text=" DATOS DE AFILIADOS ", padding=10)
        datos_frame.pack(fill="both", expand=True, padx=10, pady=5)

        control_frame = ttk.Frame(datos_frame)
        control_frame.pack(fill="x", pady=5)

        ttk.Label(control_frame, text="* Ver estructura:").pack(side="left", padx=5)
        self.cb_ver_est = ttk.Combobox(control_frame, values=["Pila", "Cola", "Lista"], 
                                        state="readonly", width=15)
        self.cb_ver_est.pack(side="left", padx=5)
        self.cb_ver_est.set("Pila")
        self.cb_ver_est.bind("<<ComboboxSelected>>", lambda e: self.actualizar_tabla())

        ttk.Button(control_frame, text="Reporte", command=self.mostrar_reporte).pack(side="right", padx=5)
        ttk.Button(control_frame, text="Eliminar", command=self.eliminar).pack(side="right", padx=5)
        ttk.Button(control_frame, text="Salir", command=self.root.quit).pack(side="right", padx=5)

        ttk.Label(control_frame, text="Reporte:").pack(side="left", padx=(20,5))
        self.ent_reporte = ttk.Entry(control_frame, width=50, state="readonly")
        self.ent_reporte.pack(side="left", padx=5)

        self.tree = ttk.Treeview(datos_frame,
                                 columns=("tipo_id", "num_id", "nom", "ing", "ser", "mod", "tar", "fec"), 
                                 show='headings', height=15)
        
        headings = [
            ("tipo_id", "Tipo de id."),
            ("num_id", "Número de id."),
            ("nom", "Nombre"),
            ("ing", "Ingresos"),
            ("ser", "Servicio"),
            ("mod", "Modalidad"),
            ("tar", "Tarifa de afiliación"),
            ("fec", "Fecha de afiliación")
        ]

        for col_id, text in headings:
            self.tree.heading(col_id, text=text)
            if col_id in ["tipo_id", "num_id", "mod"]:
                self.tree.column(col_id, width=100)
            elif col_id in ["nom", "ser"]:
                self.tree.column(col_id, width=150)
            else:
                self.tree.column(col_id, width=120)

        scrollbar = ttk.Scrollbar(datos_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def registrar(self):
        """Registra un nuevo afiliado en la estructura seleccionada."""
        if not self.cb_tipo_id.get():
            messagebox.showerror("Error", "Debe seleccionar el tipo de identificación")
            return
        if not self.ent_id.get():
            messagebox.showerror("Error", "Debe ingresar el número de identificación")
            return
        if not self.ent_nom.get():
            messagebox.showerror("Error", "Debe ingresar el nombre completo")
            return
        if not self.ent_ing.get():
            messagebox.showerror("Error", "Debe ingresar los ingresos actuales")
            return

        try:
            fecha_formateada = self.date_afiliacion.get_date().strftime("%d/%m/%Y")

            nuevo = EstructuraDatosAfiliado(
                self.cb_tipo_id.get(),
                self.ent_id.get(),
                self.ent_nom.get(),
                self.ent_ing.get(),
                self.cb_ser.get(),
                self.var_mod.get(),
                fecha_formateada
            )

            est = self.cb_est.get()
            if est == "Pila":
                self.pila.append(nuevo)
            elif est == "Cola":
                self.cola.append(nuevo)
            else:
                self.lista.append(nuevo)

            self.actualizar_tabla()
            self.actualizar_reporte()
            messagebox.showinfo("Éxito", f"Afiliado registrado exitosamente en {est}")
            self.limpiar_campos()

        except Exception as e:
            messagebox.showerror("Error", f"Error al registrar: {str(e)}")

    def eliminar(self):
        """Elimina un afiliado según la estructura seleccionada."""
        est = self.cb_ver_est.get()

        if est == "Pila":
            if not self.pila:
                messagebox.showwarning("Advertencia", "La Pila está vacía")
                return
            if messagebox.askyesno("Confirmar", "¿Desea eliminar el último registro de la Pila?"):
                eliminado = self.pila.pop()
                messagebox.showinfo("Éxito", f"Registro eliminado: {eliminado.nombre}")

        elif est == "Cola":
            if not self.cola:
                messagebox.showwarning("Advertencia", "La Cola está vacía")
                return
            if messagebox.askyesno("Confirmar", "¿Desea eliminar el primer registro de la Cola?"):
                eliminado = self.cola.popleft()
                messagebox.showinfo("Éxito", f"Registro eliminado: {eliminado.nombre}")

        else:
            id_buscada = self.ent_id.get()
            if not id_buscada:
                messagebox.showerror("Error", "Debe ingresar el número de identificación a eliminar")
                return

            encontrado = None
            for a in self.lista:
                if a.n_id == id_buscada:
                    encontrado = a
                    break

            if not encontrado:
                messagebox.showerror("Error", f"No se encontró afiliado con ID: {id_buscada}")
                return

            if messagebox.askyesno("Confirmar", f"¿Desea eliminar el registro de {encontrado.nombre}?"):
                self.lista.remove(encontrado)
                messagebox.showinfo("Éxito", f"Registro eliminado: {encontrado.nombre}")

        self.actualizar_tabla()
        self.actualizar_reporte()

    def mostrar_reporte(self):
        """Muestra el reporte en un messagebox."""
        est = self.cb_ver_est.get()

        if est == "Pila":
            if not self.pila:
                msg = "La Pila está vacía. Total recaudado: $0"
            else:
                total = sum(a.tarifa for a in self.pila)
                msg = f"Total recaudado en Pila: ${total:,.0f}\nCantidad de registros: {len(self.pila)}"

        elif est == "Cola":
            msg = f"Total personas en espera (Cola): {len(self.cola)}"

        else:
            if not self.lista:
                msg = "La Lista está vacía. Promedio de ingresos: $0"
            else:
                promedio = sum(a.ingresos for a in self.lista) / len(self.lista)
                msg = f"Promedio de ingresos en Lista: ${promedio:,.0f}\nCantidad de registros: {len(self.lista)}"

        messagebox.showinfo("Reporte de Estructura", msg)

    def actualizar_reporte(self):
        """Actualiza el campo de reporte automáticamente."""
        est = self.cb_ver_est.get()

        if est == "Pila":
            total = sum(a.tarifa for a in self.pila)
            texto = f"Total recaudado: ${total:,.0f}"
        elif est == "Cola":
            texto = f"Personas en espera: {len(self.cola)}"
        else:
            if self.lista:
                promedio = sum(a.ingresos for a in self.lista) / len(self.lista)
                texto = f"Promedio ingresos: ${promedio:,.0f}"
            else:
                texto = "Promedio ingresos: $0"

        self.ent_reporte.config(state="normal")
        self.ent_reporte.delete(0, tk.END)
        self.ent_reporte.insert(0, texto)
        self.ent_reporte.config(state="readonly")

    def actualizar_tabla(self):
        """Actualiza el TreeView con los datos de la estructura seleccionada."""
        self.tree.delete(*self.tree.get_children())
        est = self.cb_ver_est.get()

        if est == "Pila":
            data = self.pila[::-1]
        elif est == "Cola":
            data = list(self.cola)
        else:
            data = self.lista

        for a in data:
            self.tree.insert("", "end", values=(
                a.t_id,
                a.n_id,
                a.nombre,
                f"${a.ingresos:,.0f}",
                a.servicio,
                a.modalidad,
                f"${a.tarifa:,.0f}",
                a.fecha
            ))

        self.actualizar_reporte()

    def limpiar_campos(self):
        self.ent_id.delete(0, tk.END)
        self.ent_nom.delete(0, tk.END)
        self.ent_ing.delete(0, tk.END)
        self.ent_tarifa.config(state="normal")
        self.ent_tarifa.delete(0, tk.END)
        self.ent_tarifa.config(state="readonly")
        self.cb_tipo_id.set("CC")
        self.cb_ser.set("Subsidio desempleo")
        self.var_mod.set("Empleado")
        self.date_afiliacion.set_date(datetime.now())

if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionCompensandote(root)
    root.mainloop()
