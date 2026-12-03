import json
import pytest
import sys
from unittest.mock import patch
from escena import Escena
from EntradaError import EntradaError
from trabajadoresError import TrabajadoresError
from imageError import ImageError
from camError import CamError
from lightError import LightError
from figureError import FigureError
from figuras import Esfera, Plano, Cubo

@pytest.mark.parametrize("datos", [[], ["Pruebas.texto", "--trabajadores", "3"]])
def test_leer_sin_datos(datos):
    with pytest.raises(EntradaError):
        with patch.object(sys, "argv", datos):
            escena = Escena()
            escena.leer()

def test_archivo_no_encontrado():
    with patch.object(sys, "argv", ["Pruebas_Texto.json", "--trabajadores", "7"]):
        escena = Escena()
        resultado = escena.leer()
        assert resultado is None

'''Capsys, captura los datos que se imprimieron en la terminal
   tmp_path, crea un archivo temporal para que el test pueda verificar los errores'''
def test_trabajadores_invalidos_no_numericos(tmp_path, capsys):

    archivo_falso = tmp_path / "Prueba_Texto.json"
    archivo_falso.write_text("{}")
    
    with patch.object(sys, "argv", [str(archivo_falso), "--trabajadores", "Hola"]):
        escena = Escena().leer()

        salida = capsys.readouterr().out
        assert "No es del tipo númerico" in salida

def test_trabajadores_invalidos_negativos(tmp_path):

    archivo_falso = tmp_path / "Prueba_Texto.json"
    archivo_falso.write_text("{}")
    
    with pytest.raises(TrabajadoresError):
        with patch.object(sys, "argv", ["main.py", str(archivo_falso), "--trabajadores", "-5"]):
            escena = Escena().leer()

def test_json_mal_formado(tmp_path):

    archivo_roto = tmp_path / "roto.json"
    archivo_roto.write_text('{"imagen": {"ancho": 100,', encoding="utf-8")

    with pytest.raises(EntradaError):
        with patch.object(sys, "argv", ["raytracer.py", str(archivo_roto)]):
            Escena.leer()

def test_imagen_faltante_o_invalida(tmp_path):

    archivo = tmp_path / "sin_imagen.json"
    archivo.write_text(json.dumps({"fondo": [0, 0, 0]}), encoding="utf-8")
    
    with pytest.raises(ImageError):
        with patch.object(sys, "argv", ["raytracer.py", str(archivo)]):
            Escena.leer()

    archivo_dim = tmp_path / "dim_invalida.json"
    archivo_dim.write_text(json.dumps({"imagen": {"ancho": "abc", "alto": 100}}), encoding="utf-8")
    
    with pytest.raises(ImageError):
        with patch.object(sys, "argv", ["raytracer.py", str(archivo_dim)]):
            Escena.leer()

def test_camara_fov_invalido(tmp_path):
    datos = {
        "imagen": {"ancho": 100, "alto": 100},
        "camara": {"posicion": [0, 0, 3], "mira_a": [0, 0, 0], "fov": 180},
    }
    archivo = tmp_path / "cam_invalida.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")
    
    with pytest.raises(CamError):
        with patch.object(sys, "argv", ["raytracer.py", str(archivo)]):
            Escena.leer()

def test_color_y_luz_fuera_de_rango(tmp_path):
    datos_color = {
        "imagen": {"ancho": 100, "alto": 100},
        "fondo": [1.5, 0.0, 0.0],
    }
    archivo_color = tmp_path / "color_mal.json"
    archivo_color.write_text(json.dumps(datos_color), encoding="utf-8")

    with pytest.raises(EntradaError):
        with patch.object(sys, "argv", ["raytracer.py", str(archivo_color)]):
            Escena.leer()

    datos_luz = {
        "imagen": {"ancho": 100, "alto": 100},
        "luz_ambiental": -0.2,
    }
    archivo_luz = tmp_path / "luz_mal.json"
    archivo_luz.write_text(json.dumps(datos_luz), encoding="utf-8")

    with pytest.raises(LightError):
        with patch.object(sys, "argv", ["raytracer.py", str(archivo_luz)]):
            Escena.leer()

def test_objeto_desconocido_y_cubo_valido(tmp_path):
    datos_desc = {
        "imagen": {"ancho": 100, "alto": 100},
        "objetos": [{"tipo": "piramide", "color": [1, 0, 0]}],
    }
    archivo_desc = tmp_path / "desc.json"
    archivo_desc.write_text(json.dumps(datos_desc), encoding="utf-8")

    with pytest.raises(FigureError):
        with patch.object(sys, "argv", ["raytracer.py", str(archivo_desc)]):
            Escena.leer()

    datos_ok = {
        "imagen": {"ancho": 200, "alto": 100},
        "fondo": [0.1, 0.2, 0.3],
        "luz_ambiental": 0.15,
        "luces": [{"posicion": [2, 3, 4], "intensidad": 0.8}],
        "objetos": [
            {"tipo": "esfera", "centro": [0, 0, -2], "radio": 1.0, "color": [1, 0, 0]},
            {"tipo": "plano", "punto": [0, -1, 0], "normal": [0, 2, 0], "color": [0, 1, 0]},
            {"tipo": "cubo", "centro": [1, 0, -3], "lado": 2.0, "color": [0, 0, 1]},
        ],
    }
    archivo_ok = tmp_path / "valida.json"
    archivo_ok.write_text(json.dumps(datos_ok), encoding="utf-8")

    with patch.object(sys, "argv", ["raytracer.py", str(archivo_ok), "--trabajadores", "2"]):
        escena = Escena.leer()
        assert escena is not None
        assert escena.numTrabajadores == 2
        assert len(escena.objetos) == 3
        assert isinstance(escena.objetos[0], Esfera)
        assert isinstance(escena.objetos[1], Plano)
        assert isinstance(escena.objetos[2], Cubo)