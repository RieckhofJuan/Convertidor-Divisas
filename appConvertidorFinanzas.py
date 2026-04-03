import sys
from PyQt5 import QtWidgets
from controller.convertidorDivisasController import ConvertidorDivisasController

app = QtWidgets.QApplication(sys.argv)
ventana = ConvertidorDivisasController()
app.exec_()
