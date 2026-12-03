from rayo import Rayo

"""
Se usa esto por el margen de tolerancia del error de redonde de los float y asi evita que una sombra quede dentro de la 
superficie y se genere una mancha de sombra, ademas que descarta choques que sean cercanos a 0
"""
e = 1e-4

"""
Limita un numero al intervalo [0,1], pero el brillo puede ser mayor a uno si la luz esta de frente, tomando que esto es igual
1 y la luz ambiental es 0.1, entoncces la luz sera de 1.1
"""
def limitar(x):
    return max(0.0, min(1.0, x))

"""
Busca el objeto mas cercano que toca el rayo
t_max limita la distancia de esta manera se puede encontrar el choque mas cercano diferente a mej anterior 

t= distancia a lo largo del rayo hasta el choque o None si no choca

Devuelve (t, objeto) o None si el rayo no choca con nada
"""
def choque_ilum(escena, rayo, t_max=float("inf")):
    mej = None
    for o in escena.objetos:
        t = o.interseccion(rayo)
        if t is not None and e < t < t_max and (mej is None or t < mej[0]):
            mej = (t, o)
    return mej

"""
Si hay algun objeto que tapa la luz desde 'punto' si es True entonces hay una sombra
"""
def esta_sombra(escena, punto, normal, luz):
    hacia_luz = luz.posicion - punto
    distancia = hacia_luz.norma()
    direccion = hacia_luz * (1.0 / distancia)
    origen = punto + normal * e
    #t_max si hay un objeto detras de la luz, este no debe emitir sombra
    return choque_ilum(escena, Rayo(origen, direccion), t_max=distancia) is not None

"""
Calcula la dirección del rayor reflejado, considerando: R = D - 2 * (D . N) *N
"""
def reflejar(direccion, normal):
    return (direccion - normal * (2.0 * direccion.punto(normal))).normalizar()

"""
Calcula el color (r, g, b) que se ve a través del rayo
Usando el modelo de Lambert/luz difusa se implementa a cada componente limitandolo a [0, 1]
"""
def color_rayo(escena, rayo, profundidad = 3):
    choque = choque_ilum(escena, rayo)
    if choque is None:
        return tuple(escena.fondo)

    t, obj = choque
    punto = rayo.punto_en(t)
    normal = obj.normal_en(punto)
    if normal.punto(rayo.direccion) > 0:
        normal = normal * -1

    brillo = escena.luz_ambiental
    for luz in escena.luces:
        if esta_sombra(escena, punto, normal, luz):
            continue
        L = (luz.posicion - punto).normalizar()
        #max evita que la luz reste la luz si esta se encuentra por detras
        brillo += luz.intensidad * max(0.0, normal.punto(L))

    color_local = tuple(limitar(c * brillo) for c in obj.color)

    reflexion = getattr(obj, "reflexion", 0.0)
    if reflexion <= 0.0 or profundidad <= 0:
        return color_local

    direccion_reflejada = reflejar(rayo.direccion, normal)
    rayo_reflejado = Rayo(punto + normal * e, direccion_reflejada)
    color_reflejado = color_rayo(escena, rayo_reflejado, profundidad - 1)

    return tuple(
        limitar((1.0 - reflexion) * c_loc + reflexion * c_ref)
        for c_loc, c_ref in zip(color_local, color_reflejado)
    )