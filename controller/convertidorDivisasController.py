from PyQt5 import QtWidgets
from PyQt5 import uic
from PyQt5 import QtGui
from model.convertidorDivisas import Conversor

class ConvertidorDivisasController(QtWidgets.QMainWindow):
    # Método constructor de la clase
    def __init__(self):
        
        QtWidgets.QMainWindow.__init__(self)
        uic.loadUi("ui/frmConvertidorDivisas.ui", self)
        self.setWindowTitle("título de la ventana -")
        self.objetoConversor = Conversor()
        self.show()
        # relaciona controles con acciones 
        self.btnConvertir.clicked.connect(self.convertir)

    def convertir(self):
        #capturar datos
        monto = self.txtMonto.text()
        divisa = self.cboDivisa.currentText()

        #procesar datos en el model
        if divisa == "Dolar":
            valorDivisa = self.objetoConversor.convertir_a_dolar(monto)
        else:
            valorDivisa = self.objetoConversor.convertir_a_euro(monto)
        
        #mostrar la conversión
        self.lblSalida.setText(f"{valorDivisa:.2f}")
