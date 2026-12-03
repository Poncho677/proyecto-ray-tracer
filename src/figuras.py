import math
from vector import Vector

e = 10**-6

class Esfera:
    def __init__(self, centro, radio, color, reflexion = 0.0):
        self.centro = centro
        self.radio = radio
        self.color = color
        self.reflexion = reflexion

    def interseccion(self, rayo):
        oc = rayo.origen - self.centro
        a = rayo.direccion.punto(rayo.direccion)
        b = 2 * oc.punto(rayo.direccion)
        c = oc.punto(oc) - self.radio ** 2
        delta = b ** 2 - 4 * a * c

        if delta < 0:
            return None

        raiz_delta = math.sqrt(delta)
        t1 = (-b - raiz_delta) / (2 * a)
        t2 = (-b + raiz_delta) / (2 * a)
        if t1 > e:
            return t1
        if t2 > e:
            return t2
        return None

    def normal_en(self, punto):
        return (punto - self.centro).normalizar()


class Plano:
    
    def __init__(self, punto, normal, color, reflexion = 0.0):
        self.punto = punto
        self.normal = normal
        self.color = color
        self.reflexion = reflexion

    def interseccion(self, rayo):
        denom = self.normal.punto(rayo.direccion)
        if abs(denom) < e:
            return None

        t = (self.punto - rayo.origen).punto(self.normal) / denom
        if t > e:
            return t
        return None

    def normal_en(self, punto):
        return self.normal


class Cubo:
    def __init__(self, centro, lado, color, reflexion = 0.0):
        self.centro = centro
        self.lado = lado
        self.color = color
        self.reflexion = reflexion

    def interseccion(self, rayo):
        centro = [self.centro.x, self.centro.y, self.centro.z]
        origen = [rayo.origen.x, rayo.origen.y, rayo.origen.z]
        direccion = [rayo.direccion.x, rayo.direccion.y, rayo.direccion.z]
        dist_centro_lado = self.lado / 2
        t_sale = float("inf")
        t_entra = float("-inf")

        for i in range(3):
            minimo = centro[i] - dist_centro_lado
            maximo = centro[i] + dist_centro_lado
            if abs(direccion[i]) < e:
                if origen[i] < minimo or origen[i] > maximo:
                    return None
                continue
            t1 = (minimo - origen[i]) / direccion[i]
            t2 = (maximo - origen[i]) / direccion[i]
            if t1 > t2:
                t1, t2 = t2, t1
            t_sale = min(t_sale, t2)
            t_entra = max(t_entra, t1)

        if t_entra > t_sale or t_sale <= e:
            return None
        if t_entra > e:
            return t_entra
        return t_sale

    def normal_en(self, punto):
        dP = punto - self.centro
        h = self.lado / 2
        tol = 1e-5
        u, v, w = dP.x, dP.y, dP.z

        if abs(u - h) < tol:
            return Vector(1, 0, 0)
        if abs(u + h) < tol:
            return Vector(-1, 0, 0)
        if abs(v - h) < tol:
            return Vector(0, 1, 0)
        if abs(v + h) < tol:
            return Vector(0, -1, 0)
        if abs(w - h) < tol:
            return Vector(0, 0, 1)
        if abs(w + h) < tol:
            return Vector(0, 0, -1)
        return Vector(0, 1, 0)
