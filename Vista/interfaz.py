import customtkinter as ctk
from tkinter import messagebox, simpledialog


class MainView(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("LebassiShop")

        self.after(0, lambda: self.state('-zoomed', True))

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.tabview = ctk.CTkTabview(self)
        self.tabview.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        self.tab_pos = self.tabview.add("Punto de Venta")
        self.tab_inv = self.tabview.add("Inventario (Compras)")
        self.tab_hist = self.tabview.add("Historial Ventas")
        self.tab_stats = self.tabview.add("Estadísticas")
        self.tab_marcas = self.tabview.add("Marcas")

        self.setup_pos_tab()
        self.setup_inv_tab()
        self.setup_hist_tab()
        self.setup_stats_tab()
        self.setup_marcas_tab()

    def setup_pos_tab(self):
        self.tab_pos.grid_columnconfigure(0, weight=3)
        self.tab_pos.grid_columnconfigure(1, weight=2)
        self.tab_pos.grid_rowconfigure(0, weight=1)

        f_izq = ctk.CTkFrame(self.tab_pos)
        f_izq.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        f_izq.grid_columnconfigure(0, weight=1)

        self.ent_cliente = ctk.CTkEntry(f_izq, placeholder_text="Nombre del Cliente", width=450, height=45)
        self.ent_cliente.pack(pady=5)

        self.ent_punto = ctk.CTkEntry(f_izq, placeholder_text="Punto de Entrega", width=450, height=45)
        self.ent_punto.pack(pady=5)

        self.combo_marcas_pos = ctk.CTkComboBox(f_izq, width=450, height=45)
        self.combo_marcas_pos.pack(pady=5)

        f_det = ctk.CTkFrame(f_izq, fg_color="transparent")
        f_det.pack(pady=5)
        self.ent_precio = ctk.CTkEntry(f_det, placeholder_text="Precio $", width=220, height=45)
        self.ent_precio.pack(side="left", padx=5)
        self.ent_cant = ctk.CTkEntry(f_det, placeholder_text="Cant.", width=220, height=45)
        self.ent_cant.pack(side="right", padx=5)

        self.btn_add_carrito = ctk.CTkButton(f_izq, text="Añadir al Carrito", fg_color="#D35400", width=300, height=45)
        self.btn_add_carrito.pack(pady=10)
        self.ent_abono = ctk.CTkEntry(f_izq, placeholder_text="Abono Inicial $", width=450, height=45)
        self.ent_abono.pack(pady=5)

        f_der = ctk.CTkFrame(self.tab_pos, fg_color="#1B2631")
        f_der.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.txt_carrito = ctk.CTkTextbox(f_der, font=("Courier", 14))
        self.txt_carrito.pack(fill="both", expand=True, padx=15, pady=15)
        self.lbl_total = ctk.CTkLabel(f_der, text="TOTAL: $0.00", font=("Arial", 22, "bold"), text_color="#2ECC71")
        self.lbl_total.pack(pady=10)
        self.btn_finalizar = ctk.CTkButton(f_der, text="FINALIZAR VENTA", height=55, font=("Arial", 16, "bold"))
        self.btn_finalizar.pack(pady=20, padx=20, fill="x")

    def setup_inv_tab(self):
        self.tab_inv.grid_columnconfigure(0, weight=1)
        f = ctk.CTkFrame(self.tab_inv)
        f.pack(pady=50, padx=50, fill="both", expand=True)
        self.combo_marcas_inv = ctk.CTkComboBox(f, width=450, height=45)
        self.combo_marcas_inv.pack(pady=10)
        self.ent_cant_inv = ctk.CTkEntry(f, placeholder_text="Cantidad Comprada", width=450, height=45)
        self.ent_cant_inv.pack(pady=10)
        self.ent_costo_inv = ctk.CTkEntry(f, placeholder_text="Costo de Inversión $", width=450, height=45)
        self.ent_costo_inv.pack(pady=10)
        self.btn_compra = ctk.CTkButton(f, text="Registrar Adquisición", fg_color="#7D3C98", height=50, width=350)
        self.btn_compra.pack(pady=30)

    def setup_stats_tab(self):
        self.tab_stats.grid_columnconfigure(0, weight=1)
        self.tab_stats.grid_rowconfigure(1, weight=1)
        self.selector = ctk.CTkSegmentedButton(self.tab_stats, values=["Semanal", "Mensual", "Anual"])
        self.selector.set("Mensual")
        self.selector.grid(row=0, column=0, pady=15)
        self.canvas_f = ctk.CTkFrame(self.tab_stats, fg_color="white")
        self.canvas_f.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)

    def setup_hist_tab(self):
        self.tab_hist.grid_columnconfigure(0, weight=1);
        self.tab_hist.grid_rowconfigure(0, weight=1)
        self.f_hist = ctk.CTkScrollableFrame(self.tab_hist)
        self.f_hist.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

    def setup_marcas_tab(self):
        self.tab_marcas.grid_columnconfigure(0, weight=1);
        self.tab_marcas.grid_rowconfigure(2, weight=1)
        self.ent_n_marca = ctk.CTkEntry(self.tab_marcas, placeholder_text="Nombre marca", width=400, height=45)
        self.ent_n_marca.grid(row=0, column=0, pady=20)
        self.btn_m = ctk.CTkButton(self.tab_marcas, text="Añadir", fg_color="green", width=250)
        self.btn_m.grid(row=1, column=0, pady=5)
        self.f_list_m = ctk.CTkScrollableFrame(self.tab_marcas)
        self.f_list_m.grid(row=2, column=0, sticky="nsew", padx=100, pady=20)

    def mostrar_msj(self, t, m): messagebox.showinfo(t, m)

    def pedir_abono(self): return simpledialog.askfloat("Abono", "Monto del pago parcial:")

    def confirmar(self, m): return messagebox.askyesno("Confirmar", m)