import sys
import json
from camara import Camara
from Imagen import Imagen
from vector import Vector
from camError import CamError
from lightError import LightError
from trabajadoresError import TrabajadoresError
from EntradaError import EntradaError
from imageError import ImageError
from figureError import FigureError
from figuras import Esfera, Plano, Cubo

args = None

'''
 Clase Luz
 Clase auxiliar para generar las luces
'''

class Luz:

    '''
    Constructor de la clase Luz
    @parametros: posicion(Vector), intensidad
    '''
    
    def __init__(self, posicion, intensidad):
        self.posicion = posicion
        self.intensidad = intensidad

'''
 Clase Escena
 clase encargada de leer los datos del archivo json que se recibe
 y transformarlo en objetos que se puedan utilizar en las demás
 clases
'''
class Escena:

    '''
     Constructor de la clase Escena
     @parametros: objetos, luces, fondo, luz_ambiental, camara, numero de Trabajadores
    '''
    
    def __init__(self, objetos=None, luces=None, fondo=None, luz_ambiental=None, camara=None, numTrabajadores=None):
        self.objetos = objetos
        self.luces = luces
        self.fondo = fondo 
        self.luz_ambiental = luz_ambiental
        self.camara = camara
        self.numTrabajadores = numTrabajadores

    @staticmethod
    def _validar_color(color, contexto="El color"):
        if not isinstance(color, list) or len(color) != 3:
            raise EntradaError(f"{contexto} debe ser una lista de 3 componentes [r, g, b]")
        resultado = []
        for componente in color:
            if isinstance(componente, bool):
                raise EntradaError(f"{contexto} debe contener valores numéricos")
            try:
                val = float(componente)
            except (ValueError, TypeError):
                raise EntradaError(f"{contexto} debe contener valores numéricos")
            if val < 0.0 or val > 1.0:
                raise EntradaError(f"{contexto} debe estar entre intervalos de 0 a 1")
            resultado.append(val)
        return resultado

    @staticmethod
    def _leer_reflexion(item, contexto="El coeficiente de reflexión"):
        if 'reflexion' not in item:
            return 0.0
        val = item['reflexion']
        if isinstance(val, bool):
            raise FigureError(f"{contexto} debe ser un número")
        try:
            r = float(val)
        except (ValueError, TypeError):
            raise  FigureError(f"{contexto} debe ser un número")
        if r < 0.0 or r > 1.0:
            raise FigureError(f"{contexto} debe estar entre 0 y 1")
        return r

    @staticmethod
    def _leer_vector(lista, mensaje_error, clase_error=EntradaError):
        if not isinstance(lista, list) or len(lista) != 3:
            raise clase_error(mensaje_error)
        try:
            if any(isinstance(v, bool) for v in lista):
                raise clase_error(mensaje_error)
            return Vector(float(lista[0]), float(lista[1]), float(lista[2]))
        except (ValueError, TypeError):
            raise clase_error(mensaje_error)

    '''
     Método leer()
     Método encargado de leer los archivos json, para crear la escena
     Salta error si el archivo no cumple con los requisistos o es
     inválido
    '''
    
    @staticmethod
    def leer():
        args = sys.argv
        encontrado = False
        archivo = None
        for j in args:
            if ".json" in j:
                encontrado = True
                archivo = j
        if encontrado == False:
            raise EntradaError("No hay archivo json")
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                dicc = json.load(f)

            if not isinstance(dicc, dict):
                raise EntradaError("El archivo JSON debe contener un objeto raíz")

            numTrabajadores = 4
            if "--trabajadores" in args:
                t = args.index("--trabajadores")
                try:
                    if t + 1 >= len(args):
                        raise TrabajadoresError("No se ingreso el número de trabajadores")
                    numTrabajadores = int(args[t + 1])
                    if numTrabajadores < 1:
                        raise TrabajadoresError("Número invalido, porfavor ingresar números positivos mayores a 1 dentro de la capacidad de su dispositivo")
                except ValueError:
                    print(args[t + 1])
                    print("No es del tipo númerico")
                    return None

            ancho = 0
            alto = 0
            if 'imagen' in dicc:
                img = dicc['imagen']
                if not isinstance(img, dict) or 'ancho' not in img or 'alto' not in img:
                    raise ImageError("La sección 'imagen' debe incluir 'ancho' y 'alto'")
                try:
                    if isinstance(img['ancho'], bool) or isinstance(img['alto'], bool):
                        raise ImageError("El alto y el ancho de la imagen deben ser números enteros")
                    ancho = int(img['ancho'])
                    alto = int(img['alto'])
                except (ValueError, TypeError):
                    raise ImageError("El alto y el ancho de la imagen deben ser números enteros")
                if ancho <= 0 or alto <= 0:
                    raise ImageError("Tipo de dato invalido: ancho o altura menor a 0")
            else:
                raise ImageError("Falta la configuración de 'imagen' en la escena")

            camara = None
            if 'camara' in dicc:
                cam = dicc['camara']
                if not isinstance(cam, dict) or not ('posicion' in cam and 'mira_a' in cam and 'fov' in cam):
                    raise CamError("Cámara inválida")
                try:
                    if isinstance(cam['fov'], bool):
                        raise CamError("El FOV debe ser numérico")
                    fov = float(cam['fov'])
                except (ValueError, TypeError):
                    raise CamError("El FOV debe ser numérico")
                if fov <= 0 or fov >= 180:
                    raise CamError("Tipo de dato invalido: fov negativo o fuera de rango (0, 180)")
                posicion2 = Escena._leer_vector(
                    cam['posicion'],
                    "Los valores tanto de la posición de la cámara como hacia donde mira deben de ser números",
                    CamError,
                )
                mira_a = Escena._leer_vector(
                    cam['mira_a'],
                    "Los valores tanto de la posición de la cámara como hacia donde mira deben de ser números",
                    CamError,
                )
                try:
                    camara = Camara(posicion2, mira_a, fov, ancho, alto)
                except ValueError as err:
                    raise CamError(str(err))
            else:
                posicion = Vector(0, 1, 3)
                mira = Vector(0, 0, -3)
                fov = 60
                camara = Camara(posicion, mira, fov, ancho, alto)

            fondo = [0.0, 0.0, 0.0]
            if 'fondo' in dicc:
                fondo = Escena._validar_color(dicc['fondo'], "El color de fondo")

            luz_ambiental = 0.0
            if 'luz_ambiental' in dicc:
                try:
                    if isinstance(dicc['luz_ambiental'], bool):
                        raise LightError("La luz ambiental debe ser un número")
                    luz_ambiental = float(dicc['luz_ambiental'])
                except (ValueError, TypeError):
                    raise LightError("La luz ambiental debe ser un número")
                if luz_ambiental < 0.0 or luz_ambiental > 1.0:
                    raise LightError("La luz ambiental debe estar entre 0 y 1")

            luces2 = []
            if 'luces' in dicc:
                luces = dicc['luces']
                if not isinstance(luces, list):
                    raise LightError("El campo 'luces' debe ser una lista")
                for i in luces:
                    if not isinstance(i, dict) or 'posicion' not in i or 'intensidad' not in i:
                        raise LightError("Cada luz debe incluir 'posicion' e 'intensidad'")
                    pos_luz = Escena._leer_vector(
                        i['posicion'],
                        "Los valores de la posición de la luz deben de ser números",
                        LightError,
                    )
                    try:
                        if isinstance(i['intensidad'], bool):
                            raise LightError("La intensidad debe ser un número")
                        intensidad = float(i['intensidad'])
                    except (ValueError, TypeError):
                        raise LightError("La intensidad debe ser un número")
                    if intensidad < 0:
                        raise LightError("La intensidad de la luz no puede ser negativa")
                    luces2.append(Luz(pos_luz, intensidad))

            objetos = []
            if 'objetos' in dicc:
                obj = dicc['objetos']
                if not isinstance(obj, list):
                    raise FigureError("El campo 'objetos' debe ser una lista")
                esf = []
                pln = []
                cb = []
                for item in obj:
                    if not isinstance(item, dict) or 'tipo' not in item:
                        raise FigureError("Cada objeto debe especificar su 'tipo'")
                    if item['tipo'] == "esfera":
                        if 'centro' not in item or 'radio' not in item or 'color' not in item:
                            raise FigureError("La esfera requiere 'centro', 'radio' y 'color'")
                        centro = Escena._leer_vector(
                            item['centro'],
                            "El centro de la esfera debe tener número como coordenadas",
                            FigureError,
                        )
                        try:
                            if isinstance(item['radio'], bool):
                                raise EntradaError("El radio debe ser un número")
                            radio = float(item['radio'])
                        except (ValueError, TypeError):
                            raise EntradaError("El radio debe ser un número")
                        if radio <= 0:
                            raise EntradaError("La esfera debe de tener radio positivo")
                        color = Escena._validar_color(item['color'], "El color de la esfera")
                        reflexion = Escena._leer_reflexion(item)
                        esf.append(Esfera(centro, radio, color, reflexion))
                    elif item['tipo'] == "plano":
                        if 'punto' not in item or 'normal' not in item or 'color' not in item:
                            raise FigureError("El plano requiere 'punto', 'normal' y 'color'")
                        punto = Escena._leer_vector(
                            item['punto'],
                            "El punto del plano debe tener número como coordenadas",
                            FigureError,
                        )
                        normal = Escena._leer_vector(
                            item['normal'],
                            "La normal del plano debe tener número como coordenadas",
                            FigureError,
                        )
                        try:
                            normal = normal.normalizar()
                        except ValueError:
                            raise FigureError("La normal del plano no puede ser el vector cero")
                        color = Escena._validar_color(item['color'], "El color del plano")
                        reflexion = Escena._leer_reflexion(item)
                        pln.append(Plano(punto, normal, color, reflexion))
                    elif item['tipo'] == "cubo":
                        if 'centro' not in item or 'lado' not in item or 'color' not in item:
                            raise FigureError("El cubo requiere 'centro', 'lado' y 'color'")
                        centro = Escena._leer_vector(
                            item['centro'],
                            "El centro del cubo debe contener números",
                            FigureError,
                        )
                        try:
                            if isinstance(item['lado'], bool):
                                raise FigureError("El tamaño del lado es un número")
                            lado = float(item['lado'])
                        except (ValueError, TypeError):
                            raise FigureError("El tamaño del lado es un número")
                        if lado <= 0:
                            raise FigureError("El tamaño del lado debe ser positivo")
                        color = Escena._validar_color(item['color'], "El color del cubo")
                        reflexion = Escena._leer_reflexion(item)
                        cb.append(Cubo(centro, lado, color, reflexion))
                    else:
                        raise FigureError("Objeto no identificado")
                objetos = esf + pln + cb

        except FileNotFoundError:
            print("Archivo no encontrado, porfavor revisar el nombre del archivo")
            return None
        except json.JSONDecodeError as err:
            raise EntradaError(f"El archivo JSON tiene un error de sintaxis: {err.msg}")

        escena = Escena(objetos, luces2, fondo, luz_ambiental, camara, numTrabajadores)
        imagen = Imagen(ancho, alto, camara, escena)
        return escena
