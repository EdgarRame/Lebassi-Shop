import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class Controlador:
    def __init__(self, model_v, model_m, view):
        self.model_v, self.model_m, self.view = model_v, model_m, view
        self.carrito, self.total_actual = [], 0.0

        # Enlaces
        self.view.btn_add_carrito.configure(command=self.agregar_a_carrito)
        self.view.btn_finalizar.configure(command=self.finalizar_venta)
        self.view.btn_compra.configure(command=self.registrar_adquisicion)
        self.view.btn_m.configure(command=self.nueva_marca)
        self.view.selector.configure(command=self.graficar)

        self.cargar_marcas_en_combos()
        self.actualizar_historial()
        self.graficar()

    def agregar_a_carrito(self):
        """Valida stock antes de añadir al carrito visual."""
        try:
            m = self.view.combo_marcas_pos.get()
            p, c = float(self.view.ent_precio.get()), int(self.view.ent_cant.get())

            if m == "Selecciona marca":
                self.view.mostrar_msj("Atención", "Selecciona una marca del catálogo.")
                return

            stock = self.model_v.consultar_stock(m)
            if c > stock:
                self.view.mostrar_msj("Stock Insuficiente", f"Solo quedan {stock} unidades de {m}.")
                return

            sub = p * c
            self.carrito.append({"marca": m, "p": p, "c": c, "sub": sub})
            self.total_actual += sub
            self.update_ui_carrito()
        except:
            self.view.mostrar_msj("Error", "Verifica precio y cantidad.")

    def update_ui_carrito(self):
        self.view.txt_carrito.delete("0.0", "end")
        txt = "\n".join([f"{i['c']}x {i['marca']} = ${i['sub']:.2f}" for i in self.carrito])
        self.view.txt_carrito.insert("0.0", txt)
        self.view.lbl_total.configure(text=f"TOTAL: ${self.total_actual:.2f}")

    def finalizar_venta(self):
        cl, pt = self.view.ent_cliente.get(), self.view.ent_punto.get()
        ab = float(self.view.ent_abono.get() or 0)
        self.model_v.registrar_venta_publico(cl, pt, self.carrito, self.total_actual, ab)
        self.view.mostrar_msj("Operación Exitosa", f"La venta a {cl} se ha realizado.")
        self.carrito, self.total_actual = [], 0.0
        self.update_ui_carrito();
        self.actualizar_historial();
        self.graficar()

    def registrar_adquisicion(self):
        m, c, ct = self.view.combo_marcas_inv.get(), self.view.ent_cant_inv.get(), self.view.ent_costo_inv.get()
        self.model_v.registrar_compra_inventario(m, c, ct)
        self.view.mostrar_msj("Éxito", f"Adquisición de {m} registrada.")
        self.actualizar_historial()

    def graficar(self, p=None):
        datos = self.model_v.obtener_datos_stats(p or "Mensual")
        fig, ax = plt.subplots(figsize=(5, 4), dpi=100)
        ax.bar([d['_id'] for d in datos], [d['ingresos'] for d in datos], color='#2ECC71')
        plt.tight_layout()  # Evita que se corten los ejes
        for w in self.view.canvas_f.winfo_children(): w.destroy()
        canvas = FigureCanvasTkAgg(fig, master=self.view.canvas_f)
        canvas.draw();
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def cargar_marcas_en_combos(self):
        """Elimina el texto 'CTkComboBox' y pone el placeholder."""
        m = [i['nombre'] for i in self.model_m.obtener_marcas()]
        if m:
            self.view.combo_marcas_pos.configure(values=m);
            self.view.combo_marcas_inv.configure(values=m)
            # CORRECCIÓN: Ajustar el texto visible por defecto
            self.view.combo_marcas_pos.set("Selecciona marca");
            self.view.combo_marcas_inv.set("Selecciona marca")

        for w in self.view.f_list_m.winfo_children(): w.destroy()
        for i in m:
            f = ctk.CTkFrame(self.view.f_list_m);
            f.pack(fill="x", pady=2)
            ctk.CTkLabel(f, text=i).pack(side="left", padx=15)
            ctk.CTkButton(f, text="X", fg_color="red", width=30, command=lambda n=i: self.borrar_m(n)).pack(
                side="right", padx=5)

    def actualizar_historial(self):
        for w in self.view.f_hist.winfo_children(): w.destroy()
        for v in self.model_v.obtener_ventas():
            f = ctk.CTkFrame(self.view.f_hist);
            f.pack(fill="x", pady=5)
            ctk.CTkLabel(f, text=f"{v['cliente']} | ${v['total']} | Saldo: ${v['saldo']:.2f}").pack(side="left",
                                                                                                    padx=10)
            if v['estado'] == "PENDIENTE":
                ctk.CTkButton(f, text="Abonar", width=70, command=lambda id=v['_id']: self.abonar(id)).pack(
                    side="right", padx=5)
            ctk.CTkButton(f, text="X", fg_color="red", width=30, command=lambda id=v['_id']: self.borrar(id)).pack(
                side="right")

    def abonar(self, id):
        m = self.view.pedir_abono()
        if m: self.model_v.agregar_abono(id, m); self.actualizar_historial()

    def borrar(self, id):
        if self.view.confirmar("¿Borrar registro?"): self.model_v.eliminar_venta(id); self.actualizar_historial()

    def nueva_marca(self):
        n = self.view.ent_n_marca.get()
        if n: self.model_m.agregar_marca(n); self.cargar_marcas_en_combos()

    def borrar_m(self, n):
        if self.view.confirmar(f"¿Borrar {n}?"): self.model_m.eliminar_marca(n); self.cargar_marcas_en_combos()