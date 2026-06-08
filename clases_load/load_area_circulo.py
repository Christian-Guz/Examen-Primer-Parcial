from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.clase_circulo import Circulo

class DialogoCriculo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/area_circulo.ui", self)
        self.btn_calcular.clicked.connect(self.calcular_area)
        
    def calcular_area(self):
        circulo = Circulo()
        circulo.radio = float(self.txt_radio.text())
        circulo.area()
        self.lbl_resultado.setText(f"El área del círculo es: {circulo.a}")