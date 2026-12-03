import pytest
from rayo import Rayo
from vector import Vector
from figuras import Esfera
from figuras import Plano
from figuras import Cubo

BLANCO = (1.0, 1.0, 1.0)

# Tests con esferas
@pytest.mark.parametrize(
    "centro, radio, origen, direccion, esperado",
    [
        (Vector(0, 0, -3), 1, Vector(0, 0, 0), Vector(0, 0, -1), 2),
        (Vector(0, 0, -5), 5, Vector(3, 0, 0), Vector(0, 0, -1), 1),
        (Vector(1, 0, -3), 1, Vector(0, 0, 0), Vector(0, 0, -1), 3),
        (Vector(0, 0, 0), 1, Vector(0, 0, 1), Vector(0, 0, -1), 2),
    ],
)
def test_esfera_con_choque(centro, radio, origen, direccion, esperado):
    esfera = Esfera(centro, radio, BLANCO)
    rayo = Rayo(origen, direccion)
    assert esfera.interseccion(rayo) == pytest.approx(esperado)


@pytest.mark.parametrize(
    "centro, radio, origen, direccion",
    [
        (Vector(0, 0, -3), 1, Vector(0, 0, 0), Vector(0, 0, 1)),
        (Vector(1.5, 0, -3), 1, Vector(0, 0, 0), Vector(0, 0, 1)),
        (Vector(0, 0, 0.5), 0.5, Vector(0, 0, 0), Vector(0, 0, -1)),
        (Vector(0, 0, 1.5), 0.5, Vector(0, 0, 0), Vector(0, 0, -1)),
        (Vector(0.625, 0, -3), 0.375, Vector(0, 0, 0), Vector(0, 0, -1)),
    ],
)
def test_esfera_sin_choque(centro, radio, origen, direccion,):
    esfera = Esfera(centro, radio, BLANCO)
    rayo = Rayo(origen, direccion)
    assert esfera.interseccion(rayo) is None



# Tests con planos
@pytest.mark.parametrize(
    "punto, normal, origen, direccion, esperado",
    [
        (Vector(0, -1, 0), Vector(0, 1, 0), Vector(0, 0, 0), Vector(0, -1, 0), 1),
        (Vector(0, -1, 0), Vector(0, 1, 0), Vector(0, 2, 0), Vector(0, -1, 0), 3),
        (Vector(0, -1, 0), Vector(0, 1, 0), Vector(0, -3, 0), Vector(0, 1, 0), 2),
        (Vector(0, -1, 0), Vector(0, 2, 0), Vector(0, 0, 0), Vector(0, -1, 0), 1),
        (Vector(0, 1, 0), Vector(0, 1, 0), Vector(0, 0, 0), Vector(0, 1, 0), 1),
    ],
)
def test_plano_con_choque(punto, normal, origen, direccion, esperado):
    plano = Plano(punto, normal, BLANCO)
    rayo = Rayo(origen, direccion)
    assert plano.interseccion(rayo) == pytest.approx(esperado)


@pytest.mark.parametrize(
    "punto, normal, origen, direccion",
    [
        (Vector(0, -1, 0), Vector(0, 1, 0), Vector(0, 0, 0), Vector(1, 0, 0)),
        (Vector(0, -1, 0), Vector(0, 1, 0), Vector(0, 0, 0), Vector(0, 1, 0)),
        (Vector(0, -1, 0), Vector(0, 1, 0), Vector(0, -1, 0), Vector(0, -1, 0)),
        (Vector(0, 1, 0), Vector(0, 1, 0), Vector(0, 0, 0), Vector(0, -1, 0)),
    ],
)
def test_plano_sin_choque(punto, normal, origen, direccion):
    plano = Plano(punto, normal, BLANCO)
    rayo = Rayo(origen, direccion)
    assert plano.interseccion(rayo) is None



# Tests con cubos
@pytest.mark.parametrize(
    "centro, lado, origen, direccion, esperado",
    [
        (Vector(0, 0, 0), 2, Vector(-3, 0.5, 0.5), Vector(1, 0.1, 0.1), 2),
        (Vector(0, 0, 0), 2, Vector(3, 0.5, 0.5), Vector(-1, 0.1, 0.1), 2),
    ],
)
def test_cubo_con_choque(centro, lado, origen, direccion, esperado):
    cubo = Cubo(centro, lado, BLANCO)
    rayo = Rayo(origen, direccion)
    assert cubo.interseccion(rayo) == pytest.approx(esperado)


@pytest.mark.parametrize(
    "centro, lado, origen, direccion",
    [
        (Vector(0, 0, 0), 2, Vector(-3, 3, 0.5), Vector(1, 0.1, 0.1)),   # pasa por encima
        (Vector(0, 0, 0), 2, Vector(3, 0.5, 0.5), Vector(1, 0.1, 0.1)),  # cubo detrás del rayo
    ],
)
def test_cubo_sin_choque(centro, lado, origen, direccion):
    cubo = Cubo(centro, lado, BLANCO)
    rayo = Rayo(origen, direccion)
    assert cubo.interseccion(rayo) is None

@pytest.mark.parametrize(
    "centro, lado, origen, direccion, esperado",
    [
        # Rayo completamente paralelo a los ejes Y y Z (direccion.y = 0, direccion.z = 0)
        (Vector(0, 0, 0), 2, Vector(-4, 0, 0), Vector(1, 0, 0), 3),
        # Cámara dentro del cubo: debe devolver la distancia de salida
        (Vector(0, 0, 0), 2, Vector(0, 0, 0), Vector(0, 0, -1), 1),
    ],
)

def test_cubo_casos_frontera(centro, lado, origen, direccion, esperado):
    cubo = Cubo(centro, lado, BLANCO)
    rayo = Rayo(origen, direccion)
    assert cubo.interseccion(rayo) == pytest.approx(esperado)

def test_cubo_rayo_paralelo_fuera():
    cubo = Cubo(Vector(0, 0, 0), 2, BLANCO)
    rayo = Rayo(Vector(-4, 5, 0), Vector(1, 0, 0))
    assert cubo.interseccion(rayo) is None

@pytest.mark.parametrize(
    "punto, normal_esperada",
    [
        (Vector(2, 0.2, -0.3), Vector(1, 0, 0)),
        (Vector(-2, 0.2, -0.3), Vector(-1, 0, 0)),
        (Vector(0.1, 2, -0.3), Vector(0, 1, 0)),
        (Vector(0.1, -2, -0.3), Vector(0, -1, 0)),
        (Vector(0.1, -0.3, 2), Vector(0, 0, 1)),
        (Vector(0.1, -0.3, -2), Vector(0, 0, -1)),
    ],
)
def test_cubo_normales_unitarias(punto, normal_esperada):
    cubo = Cubo(Vector(0, 0, 0), 4, BLANCO)
    normal = cubo.normal_en(punto)
    assert normal == normal_esperada
    assert normal.norma() == pytest.approx(1.0)
