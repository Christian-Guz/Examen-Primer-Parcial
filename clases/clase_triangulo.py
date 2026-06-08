class Triangulo(object):
    def __init__(self, base = 0, altura = 0):
        self.base = base
        self.altura = altura
    
    def area(self):
        self.a = (self.base * self.altura) / 2
        