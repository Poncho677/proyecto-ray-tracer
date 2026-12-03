# Proyecto Final: Ray Tracer

Motor de trazado de rayos, desarrollado en **Python 3**.

**Modelado y Programación (2027-1)**

Facultad de Ciencias, UNAM

## Integrantes

- Gustavo Botello Salcido
- Aarón Cruz Escobar
- Omar Díaz Aguilar
- Lizeth Suemy Esquivel Izquierdo
- Aranza López Juárez
- Alfonso Góngora Barroso
- Emmanuel Quirino Roman

## Requisitos

- Python 3 (sin bibliotecas externas para ejecutar el programa).
- Para las pruebas se necesita `pytest`. Para instalarlo, desde la carpeta del proyecto:
  1. Crea un entorno virtual: `python3 -m venv .venv`
     (en Windows: `python -m venv .venv`)
  2. Actívalo:
     - Linux y macOS: `source .venv/bin/activate`
     - Windows (PowerShell): `.venv\Scripts\Activate.ps1`
     - Windows (cmd): `.venv\Scripts\activate.bat`
  3. Instala pytest: `python -m pip install pytest`
  4. Comprueba que quedó instalado: `python -m pytest --version`

## Ejecución

Desde la carpeta del proyecto:

    python src/raytracer.py escenas/escena1.json salida.ppm --trabajadores 4

- `escenas/escena1.json`: archivo de escena.
- `salida.ppm`: imagen que se genera (si no lo pones, se llama `salida.ppm`).
- `--trabajadores 4`: cuántos procesos reparten el cálculo (por defecto 4).

Si el archivo no existe o tiene errores, el programa muestra un mensaje de error y termina.

## Pruebas

Con el entorno virtual activado:

    python -m pytest -q

## Escenas de ejemplo

| Escena | Imagen |
|---|---|
| escenas/escena1.json | ![](escenas/resultado1.png) |
| escenas/escena2.json | ![](escenas/resultado2.png) |
| escenas/escena3.json | ![](escenas/resultado3.png) |
| escenas/snowman.json | ![](escenas/snowman.png) |

## Extras implementados

- **Reflexión:** campo opcional `"reflexion"` (de 0 a 1) en cada objeto.
  Ejemplo: `escenas/escena_reflexion.json`.
- **Cubo:** `{"tipo": "cubo", "centro": [x, y, z], "lado": 2, "color": [r, g, b]}`

## Reporte de rendimiento

Se usó una escena de 6 objetos (1 plano y 5 esferas) con 2 luces y una imagen de 400 x 225 píxeles. El render se reparte entre varios procesos con multiprocessing.Pool (clase RenderizadorParalelo en src/paralelismo.py). Se ejecutó python3 src/medir_rendimiento.py, que mide el tiempo del render con 1, 2, 4 y 8 trabajadores. Cada tiempo es el promedio de 3 ejecuciones, sin contar la lectura del JSON ni la escritura del PPM. El speedup es el tiempo con 1 trabajador entre el tiempo con n trabajadores.

| Trabajadores | Apple M2 (8 núcleos) | Speedup | AMD Ryzen 3 1300X (4 núcleos) | Speedup |
|---|---|---|---|---|
| 1 | 5.12 s | 1.00 | 5.41 s | 1.00 |
| 2 | 2.94 s | 1.74 | 3.32 s | 1.63 |
| 4 | 1.60 s | 3.19 | 2.22 s | 2.44 |
| 8 | 1.09 s | 4.72 | 2.27 s | 2.39 |

### Ley de Amdahl

La ley de Amdahl dice que el speedup con n trabajadores es:

    S(n) = 1 / ((1 - P) + P / n)

donde P es la parte del trabajo que se puede repartir. La parte que no se puede repartir, (1 - P), la hace un solo proceso sin importar cuántos trabajadores haya. Calculando P con el resultado de 2 trabajadores se obtiene P = 0.85 en el Apple M2 y P = 0.77 en el Ryzen. Con esos valores se predice el speedup con 4 y 8 trabajadores:

| Equipo | P | Trabajadores | S(n) Amdahl | S(n) medido |
|---|---|---|---|---|
| Apple M2 | 0.85 | 4 | 2.77 | 3.19 |
| Apple M2 | 0.85 | 8 | 3.92 | 4.72 |
| AMD Ryzen 3 1300X | 0.77 | 4 | 2.38 | 2.44 |
| AMD Ryzen 3 1300X | 0.77 | 8 | 3.09 | 2.39 |

### Por qué el speedup no es igual al número de trabajadores

Una parte del trabajo no se puede repartir: crear los procesos, enviar una copia de la escena a cada uno (cada proceso tiene su propia memoria) y juntar las filas al final. Por eso, al duplicar los trabajadores el tiempo no se reduce a la mitad. Con P = 0.85 el máximo posible es cerca de 7, y con P = 0.77, cerca de 4.

Además, la ley de Amdahl no toma en cuenta los límites del hardware. El Ryzen tiene 4 núcleos, así que con 8 trabajadores los procesos se turnan y el tiempo no mejora (2.22 s contra 2.27 s). En el Apple M2 el speedup medido fue mayor que el predicho; no se midió la causa, y es posible que un P estimado con solo 2 trabajadores no describa bien todos los casos. Limitaciones: se usó una sola escena y 3 ejecuciones por caso.