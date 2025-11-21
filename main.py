from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.core.window import Window

#################################
#Bloque para modificar la interfaz#
#################################
Window.clearcolor = (0.95, 0.95, 0.95, 1) # Color de la pantalla 

# Creación de la interfaz de usuario en KV
KV = """
FloatLayout:
    canvas.before:
        Color:
            rgba: (0.95, 0.95, 0.95, 1)
        Rectangle:
            pos: self.pos
            size: self.size

    
    Image:
        source: "assets/ucc_logo.png"   
        size_hint: (0.25, 0.25)           
        pos_hint: {"center_x": 0.5, "center_y": 0.82}
        allow_stretch: True
        keep_ratio: True
      
        

    TextInput:
        id: consumo
        hint_text: "Consumo mensual (kWh)"
        color: (0, 0, 0, 1)
        size_hint: (0.6, 0.08)
        pos_hint: {"center_x": 0.5, "center_y": 0.6}
        multiline: False
        input_filter: 'float'

    Button:
        text: "Calcular"
        size_hint: (0.3, 0.1)
        pos_hint: {"center_x": 0.5, "center_y": 0.45}
        background_normal: ''
        background_color: (0.2, 0.6, 0.8, 1)
        on_release: app.calcular(consumo.text)

    Label:
        text: app.resultado
        size_hint: (0.9, 0.3)
        pos_hint: {"center_x": 0.5, "center_y": 0.2}
        color: (0.1, 0.1, 0.1, 1)
"""

###############################################
#Bloque para la lógica de la calculadora solar#
###############################################

class AppSolar(App): # la clase SolarApp va a eredar todos los atributos de App
    resultado = StringProperty("Ingrese consumo y pulse Calcular")

    # Método para construir la interfaz de usuario
    def build(self):
        return Builder.load_string(KV) # Cargar la interfaz desde la cadena KV

    def calcular(self, consumo_str): # Método para realizar los cálculos solares
        try:
            E = float(consumo_str) # Convertir la entrada a float
            if E < 0:
                raise ValueError
        except:
            self.resultado = "Ingrese un número válido (kWh)." # Mensaje de error
            return
        P = E / (30 * 5)                     # kW (suponiendo 5 h pico/día)
        N = (P * 1000) / 550                 # número de paneles (550 W)
        ahorro = E * 926                     # COP/mes
        costo = N * 2100000                  # COP instalación total
        retorno = (costo / (ahorro * 12)) if ahorro > 0 else float('inf')
        area = N * 2                         # m^2 aproximados por panel

        # Actualizar el resultado con los cálculos formateados
        self.resultado = (
            f"Potencia: {P:.2f} kW\n"
            f"Paneles: {max(1, round(N))}\n"
            f"Ahorro mensual: ${ahorro:,.0f} COP\n"
            f"Costo instalación: ${costo:,.0f} COP\n"
            f"Retorno (años): {retorno:.1f}\n"
            f"Área: {area:.1f} m²"
        )
        
# Punto de entrada de la aplicación
if __name__ == "__main__":
    AppSolar().run()
