from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.clase_triangulo import Triangulo

class DialogTriangulo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/area_triangulo.ui", self)
        self.btn_calcular.clicked.connect(self.calcular_area)
    
    def calcular_area(self):
        triangulo = Triangulo()
        triangulo.base = float(self.txt_base.text())
        triangulo.altura = float(self.txt_altura.text())
        triangulo.area()
        self.lbl_resultado.setText(f"El área del triángulo es: {triangulo.a}")