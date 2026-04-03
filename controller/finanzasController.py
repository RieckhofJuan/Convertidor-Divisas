from PyQt5 import QtWidgets
from PyQt5 import uic
from PyQt5 import QtGui
from model.finanzas import Finanzas

class FinanzasController(QtWidgets.QMainWindow):
    # Método constructor de la clase
    def __init__(self):
        
        QtWidgets.QMainWindow.__init__(self)
        uic.loadUi("ui/frmFinanzas.ui", self)
        self.setWindowTitle("Finanzas Personales")
        self.objetoFinanzas = Finanzas()
        self.show()
        # relaciona controles con acciones
        self.btnRegistrar.clicked.connect(self.registrarGastos)

    def registrarGastos(self):
        #Capturar datos
        presupuesto = self.txtTotalMensual.text()
        categoria = self.cboRegistrarGastos.currentText()
        monto = self.txtMontoRegistro.text()

        #Mandar los datos al modelo
        self.objetoFinanzas.presupuesto(presupuesto)
        self.objetoFinanzas.sumarGastos(monto)

        totalRestante = self.objetoFinanzas.saldoRestante()

        #guardamos valores
        reporte = f"categoria: {categoria} | monto: {monto}"

        #Mostramos valores guardados
        self.txtSalida.appendPlainText(reporte)

        self.lblSaldoRestante.setText(f"{totalRestante}")




