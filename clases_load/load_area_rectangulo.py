from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.clase_rectangulo import Rectangulo

class DialogRectangulo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/area_rectangulo.ui", self)
        self.btn_calcular.clicked.connect(self.calcular_area)
    
    def calcular_area(self):
        rectangulo = Rectangulo()
        rectangulo.base = float(self.txt_base.text())
        rectangulo.altura = float(self.txt_altura.text())
        rectangulo.area()
        self.lbl_resultado.setText(f"El área del rectángulo es: {rectangulo.a}")