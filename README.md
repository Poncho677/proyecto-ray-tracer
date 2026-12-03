# Proyecto Final: Ray Tracer

Motor de trazado de rayos, desarrollado en **Python 3**.

**Modelado y Porgramación (2027-1)**

Facultad de Ciencias, UNAM

## Integrantes

- Gustavo Botello Salcido
- Aarón Cruz Escobar
- Emmanuel Quirino Roman
- Aranza López Juárez

## Requisitos y Ejecución

El programa no requiere bibliotecas externas para ejecutarlo, únicamente Python 3.

## Reporte de rendimiento

Esta sección del README explica cómo el render se reparte entre varios procesos.
Esto sucede con las filas de la imagen repartiéndose entre los trabajadores usando el paquete de multiprocessing
y el objeto Pool (en la clase `RenderizadorParalelo` en `src/paralelismo.py`). El cálculo se hace de manera secuencial
siempre y cuando se haga con 1 trabajador.

Para hacer la prueba se hizo una escena con 6 objetos (1 plano y 5 esferas), con 2 luces y una imagen de 400 x 225
píxeles.

Para medir el rendimiento se hizo lo siguiente:
- Se ejecutó `python3 src/medir_rendimiento.py`, que mide el tiempo del render cuando se trabaja con 1, 2, 4 y 8
  trabajadores.
- El tiempo que se imprime es el **promedio de las 3 ejecuciones**.
- Solo se midió el render. No se considera leer el archivo JSON ni escribir el archivo PPM.
- La **aceleración** se midió con el tiempo de 1 trabajador dividido entre el tiempo con n trabajadores.

Este rendimiento se midió en dos computadoras distintas.

### Resultados

El primer equipo en el que se hizo la prueba fue en uno con un procesador Apple M2 que cuenta con 8 núcleos (4 de rendimiento
y 4 de eficiencia), con la versión de Python 3.9.6. Los resultados de las pruebas fueron:

| Trabajadores | Tiempo (s) | Aceleración (Speedup) |
|---|---|---|
| 1 | 5.12 | 1.00 |
| 2 | 2.94 | 1.74 |
| 4 | 1.60 | 3.19 |
| 8 | 1.09 | 4.72 |

El otro equipo en el que se hizo la prueba fue en uno con procesador AMD Ryzen 3 1300X con 4 núcleos (y 4 hilos) y con la versión de Python 3.15.2.

| Trabajadores | Tiempo (s) | Aceleración (Speedup) |
|---|---|---|
| 1 | 5.41 | 1.00 |
| 2 | 3.32 | 1.63 |
| 4 | 2.22 | 2.44 |
| 8 | 2.27 | 2.39 |

Como vemos en los resultados, en los dos equipos el tiempo baja cuando se pasa de 1 a 2 y de 2 a 4 trabajadores, mientras que la aceleración
es menor que el número de trabajadores. Al hacer la prueba con 8 trabajadores, el primer equipo sigue mejorando en tiempo pero el segundo equipo
ya no lo hace, pues se ve que el tiempo pasa de 2.22 a 2.27.

### Análisis con la ley de Amdahl

Relacionando estos resultados con la ley de Amdahl, que estima la aceleración con n procesadores con respecto a la ejecución original con
un solo procesador:

    S(n) = 1 / ((1 - P) + (P / n))

donde P es la parte del trabajo que se puede repartir. La parte que no se puede repartir (1 − P) se sigue haciendo en un solo proceso, sin importar cuántos trabajadores haya.

Calculando P con el resultado de 2 trabajadores: P ≈ 0.85 en el primer equipo y P ≈ 0.77 en el segundo equipo.
Es decir, casi el 15 % del tiempo en el primero y el 23 % en el segundo no se reparte.

Con el P que se calculó, se puede predecir la aceleración con 4 y 8 trabajadores. Comparándolo con lo que se midió:

| Equipo | P | Trabajadores | Amdahl S(n) | S(n) Medido |
|---|---|---|---|---|
| Equipo 1 (Apple M2) | 0.85 | 4 | 2.77 | 3.19 |
| Equipo 1 (Apple M2) | 0.85 | 8 | 3.92 | 4.72 |
| Equipo 2 (AMD Ryzen 3 1300X) | 0.77 | 4 | 2.38 | 2.44 |
| Equipo 2 (AMD Ryzen 3 1300X) | 0.77 | 8 | 3.09 | 2.39 |

### Por qué la aceleración no es igual al número de trabajadores

En general, se sabe que una parte del trabajo no se puede repartir y se hace en un solo proceso,
sin importar cuántos trabajadores haya, es por eso que al duplicar los trabajadores, el tiempo no se
reduce a la mitad.
En el programa esa parte puede incluir crear los procesos, enviar una copia de la escena a cada uno
(cada proceso tiene su propia memoria) y juntar las filas al final. No se mide cada costo por separado.

Además, la ley de Amdahl supone que no hay otros límites de hardware, pues cuando los hay, la
aceleración puede salir distinta de la que se calculó en el modelo.

- En el **Equipo 1 (Apple M2).** Con P ≈ 0.85, el límite es cerca de 7 y con 8 trabajadores se
  llegó a 4.72. Con 4 y con 8 trabajadores se midió una mejora mayor de la que dice el modelo (pues dio 3.19 contra 2.77,
  y 4.72 contra 3.92). Pero aún no se puede decir la causa pues P estimado con un solo dato no sirve igual para todos los casos.

- En el **Equipo 2 (AMD Ryzen 3 1300X).** Con P ≈ 0.77, el límite es cerca de 4. Con 4 trabajadores el modelo se acerca (2.38 contra 2.44).
  Pero con 8 ya no mejora pues el tiempo es 2.22 segundos con 4 y 2.27 segundos con 8, y el modelo dice 3.09 contra 2.39 medido.
  Esto puede pasar porque el procesador solo tiene 4 núcleos, así que los 8 procesos se turnan para usarlos.
  Pero como se mencionó antes, la ley de Amdahl no toma en cuenta esa limitación.

### Conclusión

Repartir el render entre varios procesos sí reduce el tiempo: con 4 trabajadores, de 5.12 segundos a 1.60 segundos en el Equipo 1
y de 5.41 segundos a 2.22 segundos en el Equipo 2. Pero la aceleración no llega al número de trabajadores, porque una parte del trabajo
no se puede repartir. Además, el hardware también pone un límite, como se vio en el Equipo 2, que tiene 4 núcleos, por lo que usar 8
trabajadores no mejora el tiempo.

Estos resultados tienen sus limitaciones, pues solo se midió el render, con una escena y 3 ejecuciones por caso, y el P que fue estimado
con 2 trabajadores no explica todos los casos, como se vio en el Equipo 1.