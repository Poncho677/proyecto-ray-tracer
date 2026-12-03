import sys
from escena import Escena
from Imagen import Imagen
from EntradaError import EntradaError
from APPM import APPM

escena = Escena().leer() #Lee la escena

#Si sale mal la lectura se detiene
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

ancho = escena.camara.ancho
altura = escena.camara.alto

mi_imagen = Imagen(ancho, altura, escena.camara, escena)

matriz = mi_imagen.render()


escritor = APPM(ruta)
escritor.escribir(matriz)
