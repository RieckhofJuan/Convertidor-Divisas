import sys
from PyQt5 import QtWidgets
from controller.finanzasController import FinanzasController

app = QtWidgets.QApplication(sys.argv)
ventana = FinanzasController()
app.exec_()
