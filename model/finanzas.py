class Finanzas:
    def __init__(self):
        self.presupuestoMensual = 0
        self.gastosMensuales = 0

    def presupuesto(self, monto):
        self.presupuestoMensual = int(monto)

    def sumarGastos(self, valor):
        self.gastosMensuales += int(valor) 

    def saldoRestante(self):
        return self.presupuestoMensual - self.gastosMensuales