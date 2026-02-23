from Modelo.venta_modelo import Venta_modelo
from Modelo.marca_modelo import MarcaModel
from Vista.interfaz import MainView
from Controlador.controlador import Controlador

def main():
    modelo_v = Venta_modelo()
    modelo_m = MarcaModel() # Nuevo modelo
    vista = MainView()
    controlador = Controlador(modelo_v, modelo_m, vista)
    vista.mainloop()

if __name__ == "__main__":
    main()