import sys
from escena import Escena
from Imagen import Imagen
from EntradaError import EntradaError
from APPM import APPM
from paralelismo import RenderizadorParalelo

def main():
    escena = Escena().leer()
    if escena is None:
        sys.exit(1)
        
    if len(sys.argv) > 1:
        args = sys.argv
    else:
        raise EntradaError("No se recibió texto alguno")

    ruta = None
    encontrado = False
    for k in args:
        if ".ppm" in k:
            ruta = k
            encontrado = True
                
    if encontrado == False:
        ruta = "salida.ppm"

    #mi_imagen = Imagen(escena.camara.ancho, escena.camara.alto, escena.camara, escena)

    render = RenderizadorParalelo(escena.numTrabajadores)

    matriz = render.renderizar(escena, escena.camara)

    escritor = APPM(ruta)
    escritor.escribir(matriz)

if __name__ == "__main__":
    main()
