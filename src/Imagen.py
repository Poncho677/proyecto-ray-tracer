from MatrizPPM import MatrizPPM  
from iluminacion import color_rayo

class Imagen:
    def __init__(self, ancho, alto, camara, escena):
        self.ancho = ancho
        self.alto = alto
        self.camara = camara
        self.escena = escena

    def calcular_pixel(self, i, j):
    	rayo = self.camara.generar_rayo(i,j)
    	color = color_rayo(self.escena, rayo)
        
        return color

     

    def render(self, fila_inicio=0, fila_fin=None): #divide filas dependiendo de los procesos seleccionados
	    if fila_fin is None:
	        fila_fin = self.alto
	        
	    matriz = MatrizPPM(self.ancho, fila_fin - fila_inicio)
	    
	    for j in range(fila_inicio, fila_fin):
	        for i in range(self.ancho):
	            color = self.calcular_pixel(i, j)
	            matriz.set(i, j - fila_inicio, color) 
	            
	    return matriz
		