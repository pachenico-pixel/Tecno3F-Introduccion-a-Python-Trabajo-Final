"""
CONVERSOR GRAFICO DE TEMPERATURAS Y MONEDAS
---------------------------------------------
Entorno grafico (tkinter) que permite convertir:
  - Temperaturas: Celsius, Fahrenheit, Kelvin
  - Monedas: Peso Argentino, Dolar, Euro, Real (tasas de cambio fijas
    a modo de ejemplo, ya que no se cuenta con conexion a internet)
"""

import tkinter as tk
from tkinter import ttk, messagebox

# ---------------------------------------------------------------------------
# Conversion de temperaturas
# ---------------------------------------------------------------------------

def convertir_temperatura(valor, origen, destino):
    # Primero pasamos todo a Celsius como unidad intermedia
    if origen == "Celsius":
        celsius = valor
    elif origen == "Fahrenheit":
        celsius = (valor - 32) * 5 / 9
    elif origen == "Kelvin":
        celsius = valor - 273.15

    # Luego convertimos de Celsius a la unidad destino
    if destino == "Celsius":
        return celsius
    elif destino == "Fahrenheit":
        return celsius * 9 / 5 + 32
    elif destino == "Kelvin":
        return celsius + 273.15


# ---------------------------------------------------------------------------
# Conversion de monedas (tasas fijas de ejemplo, respecto al Peso Argentino)
# ---------------------------------------------------------------------------

TASAS_RESPECTO_ARS = {
    "Peso Argentino (ARS)": 1,
    "Dolar (USD)": 1200,
    "Euro (EUR)": 1300,
    "Real (BRL)": 220,
}


def convertir_moneda(valor, origen, destino):
    # Convertimos el valor de origen a ARS y luego de ARS a destino
    valor_en_ars = valor * TASAS_RESPECTO_ARS[origen]
    return valor_en_ars / TASAS_RESPECTO_ARS[destino]


# ---------------------------------------------------------------------------
# Interfaz grafica
# ---------------------------------------------------------------------------

class ConversorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Conversor de Temperaturas y Monedas")
        self.geometry("420x320")
        self.resizable(False, False)

        self.tipo_conversion = tk.StringVar(value="Temperatura")

        self._crear_widgets()
        self._actualizar_opciones()

    def _crear_widgets(self):
        padding = {"padx": 10, "pady": 8}

        # Selector de tipo de conversion
        frame_tipo = ttk.LabelFrame(self, text="Tipo de conversion")
        frame_tipo.pack(fill="x", **padding)

        combo_tipo = ttk.Combobox(
            frame_tipo,
            textvariable=self.tipo_conversion,
            values=["Temperatura", "Moneda"],
            state="readonly",
        )
        combo_tipo.pack(fill="x", padx=10, pady=10)
        combo_tipo.bind("<<ComboboxSelected>>", lambda e: self._actualizar_opciones())

        # Frame principal de conversion
        frame_conv = ttk.LabelFrame(self, text="Datos de conversion")
        frame_conv.pack(fill="x", **padding)

        ttk.Label(frame_conv, text="Valor:").grid(row=0, column=0, sticky="w", padx=10, pady=8)
        self.entry_valor = ttk.Entry(frame_conv)
        self.entry_valor.grid(row=0, column=1, padx=10, pady=8, sticky="ew")

        ttk.Label(frame_conv, text="De:").grid(row=1, column=0, sticky="w", padx=10, pady=8)
        self.combo_origen = ttk.Combobox(frame_conv, state="readonly")
        self.combo_origen.grid(row=1, column=1, padx=10, pady=8, sticky="ew")

        ttk.Label(frame_conv, text="A:").grid(row=2, column=0, sticky="w", padx=10, pady=8)
        self.combo_destino = ttk.Combobox(frame_conv, state="readonly")
        self.combo_destino.grid(row=2, column=1, padx=10, pady=8, sticky="ew")

        frame_conv.columnconfigure(1, weight=1)

        # Boton de conversion
        boton = ttk.Button(self, text="Convertir", command=self._convertir)
        boton.pack(pady=10)

        # Resultado
        self.label_resultado = ttk.Label(
            self, text="Resultado: -", font=("Arial", 12, "bold")
        )
        self.label_resultado.pack(pady=10)

    def _actualizar_opciones(self):
        if self.tipo_conversion.get() == "Temperatura":
            opciones = ["Celsius", "Fahrenheit", "Kelvin"]
        else:
            opciones = list(TASAS_RESPECTO_ARS.keys())

        self.combo_origen["values"] = opciones
        self.combo_destino["values"] = opciones
        self.combo_origen.current(0)
        self.combo_destino.current(1)
        self.label_resultado.config(text="Resultado: -")

    def _convertir(self):
        texto_valor = self.entry_valor.get().strip().replace(",", ".")

        try:
            valor = float(texto_valor)
        except ValueError:
            messagebox.showerror("Error", "Ingrese un valor numerico valido.")
            return

        origen = self.combo_origen.get()
        destino = self.combo_destino.get()

        if not origen or not destino:
            messagebox.showerror("Error", "Seleccione unidad de origen y destino.")
            return

        if self.tipo_conversion.get() == "Temperatura":
            resultado = convertir_temperatura(valor, origen, destino)
            unidad_simbolo = {"Celsius": "°C", "Fahrenheit": "°F", "Kelvin": "K"}
            texto = f"Resultado: {resultado:.2f} {unidad_simbolo[destino]}"
        else:
            resultado = convertir_moneda(valor, origen, destino)
            texto = f"Resultado: {resultado:,.2f} {destino}"

        self.label_resultado.config(text=texto)


if __name__ == "__main__":
    app = ConversorApp()
    app.mainloop()
