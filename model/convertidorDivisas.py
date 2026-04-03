class Conversor:
    def __init__(self):
        # Precios de venta aproximados en Perú hoy
        self.tasa_dolar = 3.75
        self.tasa_euro = 4.05

    def convertir_a_dolar(self, soles):
        return float(soles) / self.tasa_dolar

    def convertir_a_euro(self, soles):
        return float(soles) / self.tasa_euro