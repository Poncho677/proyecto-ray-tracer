import sys
import json
from imageError import ImageError
from camara import Camara
from Imagen import Imagen
from vector import Vector
from camError import CamError
from lightError import LightError
from trabajadoresError import TrabajadoresError
from EntradaError import EntradaError
from imageError import ImageError
from figureError import FigureError
from figuras import Esfera, Plano

args = None

class Luz:
    def __init__(self, posicion, intensidad):
        self.posicion = posicion
        self.intensidad = intensidad

class Escena:
    def __init__(self, objetos=None, luces=None, fondo=None, luz_ambiental=None, camara=None, numTrabajadores=None):
        self.objetos = objetos
        self.luces = luces
        self.fondo = fondo 
        self.luz_ambiental = luz_ambiental
        self.camara = camara
        self.numTrabajadores = numTrabajadores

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
            dicc = json.load(open(archivo))
            numTrabajadores = 4
            if "--trabajadores" in args:
                t = args.index("--trabajadores")
                try:
                    if t+1 >= len(args):
                        raise TrabajadoresError("No se ingreso el número de trabajadores")
                    numTrabajadores = int(args[t+1])
                    if numTrabajadores < 1:
                        raise TrabajadoresError("Número invalido, porfavor ingresar números positivos mayores a 1 dentro de la capacidad de su dispositivo")
                            
                except ValueError:
                    print(args[t+1])
                    print("No es del tipo númerico")
                    return None

            ancho = 0
            alto = 0
            if 'imagen' in dicc:
                img = dicc['imagen']
                ancho = img['ancho']
                alto = img['alto']
                try:
                    ancho = int(ancho)
                    alto = int(alto)
                except ImageError:
                    print("El alto y el ancho de la imagen deben ser números enteros")
                    return None
                if ancho <= 0 or alto <= 0:
                    raise ImageError("Tipo de dato invalido: ancho o altura menor a 0")

            camara = None
            if 'camara' in dicc:
                cam = dicc['camara']
                posicion = cam['posicion']
                mira = cam['mira_a']
                fov = cam['fov']
                if 'posicion' in cam and 'mira_a' in cam and 'fov' in cam:
                    if fov <= 0 or fov >= 180:
                        raise CamError("Tipo de dato invalido: fov negativo")
                    posicion2 = Vector(posicion[0], posicion[1], posicion[2])
                    mira_a = Vector(mira[0], mira[1], mira[2])
                    camara = Camara(posicion2, mira_a, fov, ancho, alto)
                else:
                    raise CamError("Cámara inválida")
            else:
                posicion = Vector(0, 1, 3)
                mira = Vector(0, 0, -3)
                fov = 60
                camara = Camara(posicion, mira, fov, ancho, alto)

            fondo = Vector(0, 0, 0)
            if 'fondo' in dicc:
                fondo = dicc['fondo']

            luz_ambiental = 0
            if 'luz_ambiental' in dicc:
                luz_ambiental = dicc['luz_ambiental']

            luces2 = []
            if 'luces' in dicc:
                luces = dicc['luces']
                for i in luces:
                    luces2.append(Luz(Vector(i['posicion'][0], i['posicion'][1], i['posicion'][2]), i['intensidad']))

            objetos = []
            if 'objetos' in dicc:
                obj = dicc['objetos']
                esf = []
                pln = []
                for i in range(len(obj)):
                    if obj[i]['tipo'] == "esfera" or obj[i]['tipo'] == "plano":
                        if obj[i]['tipo'] == "esfera":
                            centro = Vector(obj[i]['centro'][0], obj[i]['centro'][1], obj[i]['centro'][2])
                            radio = obj[i]['radio']
                            try:
                                radio = float(radio)
                            except EntradaError:
                                print("El radio debe ser un número")
                                return None
                            if radio < 0:
                                raise EntradaError("La esfera debe de tener radio positivo")
                            color = obj[i]['color']
                            for j in color:
                                try:
                                    c = float(j)
                                except FigureError:
                                    print("Todos los colores deben de ser números")
                                    return None
                                if c < 0.0 or c > 1.0:
                                    raise EntradaError("El color debe estar entre intervalos de 0 a 1")
                            esf.append(Esfera(centro, radio, color))
                        if obj[i]['tipo'] == "plano":
                            punto = Vector(obj[i]['punto'][0], obj[i]['punto'][1], obj[i]['punto'][2])
                            normal = Vector(obj[i]['normal'][0], obj[i]['normal'][1], obj[i]['normal'][2])
                            normal = normal.normalizar()
                            color = obj[i]['color']
                            for j in color:
                                try:
                                    c = float(j)
                                except FigureError:
                                    print("Todos los colores deben de ser números")
                                    return None
                                if c < 0.0 or c > 1.0:
                                    raise EntradaError("El color debe estar entre intervalos de 0 a 1")
                            pln.append(Plano(punto, normal, color))
                    else:
                        raise EntradaInvalida("Objeto no identificado")
                objetos = esf + pln

        except FileNotFoundError:
            print("Archivo no encontrado, porfavor revisar el nombre del archivo")
            return None

        escena = Escena(objetos, luces2, fondo, luz_ambiental, camara, numTrabajadores)
        imagen = Imagen(ancho, alto, camara, escena)
        return escena
        
