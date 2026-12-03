import sys
from escena import Escena
from Imagen import Imagen
from EntradaError import EntradaError
from APPM import APPM
from paralelismo import RenderizadorParalelo
from camError import CamError 
from figureError import FigureError
from imageError import ImageError
from lightError import LightError
from trabajadoresError import TrabajadoresError

    
def main():
    if len(sys.argv) <= 1:
        print("Error: No se recibió archivo de escena. Uso: python raytracer.py <escena.json> <salida.ppm> [--trabajadores N]")
        sys.exit(1)

    try:
        escena = Escena().leer()
        if escena is None:
            sys.exit(1)

        ruta = "salida.ppm"
        for k in sys.argv[1:]:
            if k.endswith(".ppm"):
                ruta = k
                break

        render = RenderizadorParalelo(escena.numTrabajadores)
        matriz = render.renderizar(escena, escena.camara)

        escritor = APPM(ruta)
        escritor.escribir(matriz)
    except (
        EntradaError,
        TrabajadoresError,
        ImageError,
        CamError,
        LightError,
        FigureError,
        OSError,
    ) as err:
        print(f"Error: {err}")
        sys.exit(1)
    except Exception as err:
        print(f"Error al procesar la escena: {err}")
        sys.exit(1)

if __name__ == "__main__":
    main()
