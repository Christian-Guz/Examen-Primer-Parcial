class Circulo(object):
    def __init__(self, radio = 0):
        self.radio = radio
        
    def area(self):
        self.a = 3.1416 * (self.radio ** 2)
        