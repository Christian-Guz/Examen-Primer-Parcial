from PyQt5.QtWidgets import QMainWindow
from PyQt5 import uic
from clases_load.load_area_triangulo import DialogTriangulo
from clases_load.load_area_rectangulo import DialogRectangulo
from clases_load.load_area_circulo import DialogoCriculo

class Menu(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/MenuPrincipal.ui", self)
        
        self.action_triangulo.triggered.connect(self.abrir_triangulo)
        self.action_rectangulo.triggered.connect(self.abrir_rectangulo)
        self.action_circulo.triggered.connect(self.abrir_circulo)
        self.actionSalir.triggered.connect(self.salir)
        
    def abrir_triangulo(self):
        triangulo = DialogTriangulo()
        triangulo.exec_()
    
    def abrir_rectangulo(self):
        rectangulo = DialogRectangulo()
        rectangulo.exec_()
    
    def abrir_circulo(self):
        circulo = DialogoCriculo()
        circulo.exec_()
    
    def salir(self):
        return super().close()