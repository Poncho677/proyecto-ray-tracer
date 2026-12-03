# Declaración de uso de Inteligencia Artificial

**Actividad:**
Proyecto final: Ray Tracer

**Integrantes:**
- Gustavo Botello Salcido
- Aarón Cruz Escobar
- Omar Díaz Aguilar
- Lizeth Suemy Esquivel Izquierdo
- Aranza López Juárez
- Alfonso Góngora Barroso
- Emmanuel Quirino Roman


**Fecha:**
9/Nov/2026

> Esta declaración es obligatoria en toda tarea, práctica y en el proyecto final.
> **No da ni quita puntos**: es un reporte adicional que se revisa aparte y se
> devuelve con comentarios. **No se evalúa cuánta IA usaron**, sino si pueden
> dar cuenta de lo que entregaron.

---

## 0. ¿Se usó IA en esta actividad?

- [ ] **No.** Firmen la última sección y terminen. Con eso queda completa.
- [x] **Sí.** Contesten los cinco puntos.

---

## 1. Herramienta(s) utilizada(s)

| Herramienta               | Versión o modelo, si lo saben |
| ------------------------- | ----------------------------- |
| Claude ia                 | Sonet 5.5                     |
| Autocompletado de VS Code |
| Gemini                    | Gemini 4 Hydrogen             |


> Cuenta también el autocompletado del editor (Copilot y similares). Si sólo
> fue eso, basta con decirlo en un renglón y seguir al punto 4.

---

## 2. Objetivo del uso

| Para qué la usamos                                                                        | En qué parte del entregable                                                                                   |
| ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Apoyo en sustitución y resolución de las cuadráticas del plano y esfera cuando me atoraba | Métodos de interseccion de las clases Esfera y Plaano en   figuras.py                                           |
| Generación de algunos casos de frontera para probar la intersección en plano y esfera     | test_figuras.py: test_esfera_con_choque, test_esfera_sin_choque, test_plano_con_choque, test_plano_sin_choque |
| Crear un gradiente de colores                                                             | escena2.json                                                                                                  |
| Considerar que otros errores pueden surgir al momento de leer el texto | escena.py
| Apoyo para los posibles usos del paquete multiprocessing y explicación de como funciona el objeto Pool | paralelismo.py: RenderizadorParalelo |
| Revisar que no hubiera errores de lectura, apoyo para corregir las normales del cubo | escena.py, raytracer.py figuras.py |
| Orientarme en la parte de vectores y rayos de cámara cuando no sabía cómo seguir, y explicarme el método que genera el rayo de cada píxel | vector.py, camara.py |
|Entender como se comporta flotantes con ciertos valores |iluminacion.py|
|Entender la diferencia entre p3 y p6, | APPM.py|
|Recomendación y entendimiento de como manejar la matriz y sus colores| MatirzPPM.py |


> Sean específicos. _"Para la tarea"_ no dice nada.
> _"Para generar las pruebas de `minimo_de_llaves`"_ sí.

---

## 3. Prompts principales

Textuales, tal como los escribieron. No los limpien ni los reescriban.

```
en plano, dame casos frontera dode d= 1 y d = -1, igual con t y en esfera dame delta = 1 y -1,  igual t1, t2, pq solo se me
ocurrieron cunado es 0
```

```
los que tengo que desarrollar son : |P(t) − C|² = r² y (P(t) − Q) · N = 0 vea¿
```

```
aiiuuuuuudaaaaaa muestrame el proceso completo de sustitucion y resolucion de la cuadratica, de la esfera y el plano, ya m atore
```

```
hazme un gradiente de color de este:
97, 28, 161
que es como morado, a este49, 168, 57
```

```
perdon, solo 5 puntos
```

```
quedo medio feo.. mejor de ese morado inicial a un rojo
```

```
sigue feo.. sabes? mejor a un azul, como un color indigo
```
```
¿Qué otros errores pueden ocurrir?
```

```
Puedes orientarme acerca de los posibles usos del paquete multiprocessing y explicarme como es que funciona o para que sirve Pool?
```

```
Hola, estoy haciendo vector.py y camara.py (con sus respectivas pruebas), ¿podrías revisar lo que llevo hasta ahora?
```
```
¿Podrías explicarme por completo el método generar_rayo y sus parámetros?
```
```
No entiendo, acabo de agregar el primer test pero ¿podrías volve a explicarme cómo debería ser el método generar rayo? ¿Por qué asignaste el nombre de i, j, u, v?
```
```
porque se usa 1e-4 y no 10**-6 como esta en figuras para e?  
```

```
8. Imagen. La imagen se escribe en formato PPM (P3 o P6).
a que se refiere p3 o p6?
```

```
no entiendo osea p3 es darle valores a los colores rgb, por ejemplo 5 de rojo 3 de azul y 2 de verde por ejemplo, y p6 es..?
```
```
antes de continuar explicame por que no se hcae la matriz e manera covencional que es con dos for (por ejemplo en java se hace así) y relleno digamos que ya tiene un valor determinado? el 0 , 0, 0 en rgb?
```
---

## 4. Cómo se incorporó o se descartó lo obtenido

**Éste es el punto que más pesa.**

| Qué produjo la herramienta                        | ¿Aceptado, modificado o descartado? | Por qué                                                                                                                                                                                                                | Dónde quedó (archivo / commit)                                                |
| ------------------------------------------------- | ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Resolucón paso a paso de ecuaciones cuadráticas   | Rechazado                           | A pesar de que me dió las soluciones, lo que hice fue comparar donde me atoré con lo que me dió claude, después yo seguí con la solucón y volví a comparar con lo que me dió claude cuando llegue a la respuesta final | Figuras.py, metodo interseccion de plano y esfera, commits: fbe44d9 y 3b9ebbd |
| Casos de prueba para casos frontera               | Aceptado                            | Probaban casos que no sabía como llegar a ellos                                                                                                                                                                        | test_figuras.py, commit: 2882bf1                                              |
| Unos códigos rgb para hacer un gradiente de color | Modificado                          | Sólo me dio los valores rgb, tuve que adaptarlos al codigo                                                                                                                                                             | escena3.json, commit: 7826a61                                                 |
| Casos en los que no se verificaba que el color estaba entre los intervalos 0 y 1, y casos en los que no se verificaba que los objetos se pudieran manejar | Aceptado | En cuanto a los colores, el código no tiene la capacidad de manejar colores mayores a 1 o menores a 0, puesto que al multiplicar por 255, da un número más grande de lo que puede aceptar en colores RGB, y los objetos no identificados no pueden ser construidos, serían ignorados | escena.py, commit: 077a79c |
| Explicación del paquete multiprocessing y ejemplos del uso de la herramienta Pool | Modificado | Solo me dió la explicación y los ejemplos, más no la implementación específica para el proyecto | paralelismo.py, commit ee7266c |
| Correcciones al manejo de excepciones en la lectura del JSON, ajuste matemático en la normal e intersección del cubo y casos de prueba nuevos | Modificado | Me hizo ver algunos posibles errores, así lo adapté en `escena.py` y `raytracer.py` para que el programa mostrara mensajes limpios en terminal sin romper los tests de `test_escena.py`; además se ajustó `normal_en` del cubo de acuerdo a las definiciones y ejemplos que me dio, así cambie la implementación para que devolviera vectores unitarios | escena.py, raytracer.py, figuras.py, test_escena.py y test_figuras.py |
| Explicación del método generar_rayo de la cámara (pantalla virtual a distancia 1, desplazamiento horizontal y vertical, normalizar la dirección) | Modificado | La fórmula venía con los nombres i, j, u, v; los cambié a columna, fila, desplazamiento_horizontal y desplazamiento_vertical para que se lea en español, y la fui escribiendo en TDD | src/camara.py, commits 301e735, db89ab9, e8c428a, 750a8a5 |
|Explicacion del porque se usaba ese valor como epsilon y no como el de figuras|Aceptado|Me dio una explicacion que encajaba en el problema que tenia en su momento y justamente el porque de este|iluminacion.py commit dfa9a74|
| ¡Excelente pregunta! En el formato de imagen PPM (Portable Pixel Map), las etiquetas P3 y P6 indican la "versión" o el modo en que se van a escribir los datos de los píxeles dentro del archivo.| Aceptado | Por que nada mas era una explicación | Solo era para entendimiento |
| Una MatrizPPM es la imagen ya calculada, en memoria, antes de escribirla al archivo. No sabe de rayos, ni de luces, ni de cámaras. Solo sabe de colores por píxel. Su único trabajo es... | modificado | es que no entendía cosas que usaba de python y su explicación así que lo hice algo java, pero pues para sacarla tipo la tipografí, y solo era guia de puntos lo que me mando de codigo | MatrizPPM.py |

Guardar una cuadrícula de colores RGB con valores en [0.0, 1.0] (tal como salen del raytracer).

Permitir escribir y leer un color en una posición (i, j).

Convertir toda esa cuadrícula a bytes enteros [0, 255], aplicando el clamp (recortar a 0 y 1 antes de multiplicar por 255). Esto es lo que tu equipo llama "cuidar la suma a máximo 1 del brillo".


> **"Lo descartamos" es una respuesta excelente**, si dicen por qué.
> Una declaración donde todo se aceptó sin cambios es una declaración que
> no muestra criterio.

### 4.1 Si la usaron para el análisis: el contraste

Se les pidió intentarlo primero por su cuenta. Si lo hicieron así:

|                                                                      |                                                                                            |
| -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| ¿Qué encontró la herramienta que ustedes **no** habían notado?       | Un pequeño error cuando escribí los metodos de intersección (puse \* en lugar de .punto()). <br>Un método que para cada píxel, genera el rayo desde la cámara, y cómo plantearlo a distancia 1. <br>El porque se usa 1e-1 como el epsilon que arregla el problema con los flotantes al implementar iluminacion.|
| ¿Qué **no** encontró, que en este curso sí consideramos un problema? | No me recomendó refactorizar epsilon en interseccion. <br>Que las dos fórmulas de generar rayo casi repiten la misma conversión de pixel (sólo cambia el signo), así que convendría una función auxiliar. <br> Si se llegara a intentar con otros valores seguiria el error por ejemplo 1e-3.|

> La segunda es la que más nos interesa. Una herramienta suele no señalar la
> duplicación de código, porque el programa funciona igual. Ustedes ya saben
> por qué eso sí importa.
>
> Si no usaron IA para el análisis, escriban _"no aplica"_.

### 4.2 ¿Cómo verificaron que lo que incorporaron era correcto?

Las soluciones de cuadráticas que me dió se acercaban a lo que tenía yo, sólo tuve que comparar lo que me dió con lo que llevaba yo y al final yo llegue a mi respuesta, la comparé con la de claude y ambas coincidian. Y los casos de prueba probaban casos forntera y pasaban

El gradiente de colores era correcto

Rectifiqué la información buscando en foros de internet y videos de Youtube, y comprobé que lo que me dijo era correcto. Además que las pruebas que se hicieron posteriormente pasaron sin problema alguno.

Con ayuda de su consejo pude renderizar la escena del cubo, llegando al resultado de que las caras y sobra estan mejor iluminadas.

Ejecuté pytest después de cada paso y todas pasan; al terminar generar_rayo eran 64 pruebas. Además comparé las direcciones de las esquinas de una imagen 2×2 con fov 90 contra la fórmula.

Al ejecutar varias pruebas para ver como se comportaba iluminacion ya no se presentaban machas de sombras que no debian estar.

> Una prueba que escribieron, una ejecución, un contraste contra las notas de
> clase o contra el enunciado. _"Lo revisamos"_ no es una verificación.

---

## 5. Reflexión

### 5.1 ¿Qué limitación concreta observaron **en esta actividad**?

No recomendó refactorizar epsilon, y también me generó casos frontera que ya tenía cuando claramente le indiqué cuales me hacían falta

Ninguno

> Concreta. No _"a veces se equivoca"_, sino _"propuso pruebas sólo para
> m = 4 y nunca para órdenes impares, porque no conocía la definición del
> laboratorio"_.

### 5.2 ¿Qué harían distinto la próxima vez?

No rendirme tan fácilmente.. no era tan difícil como pensaba, solamente no se me ocurría como seguir

Encontrar por mi cuenta un buen gradiente de color

Tener una mejor comunicación con mis compañeros

Ser más exhaustivo en la investigación acerca de herramientas de lenguajes de programación.

Antes de escribir generar_rayo, calcularía a mano la dirección de un píxel con un ejemplo sencillo, para entender la fórmula antes de pasarla al código y no después.

Investigar mas sobre como funcionan los tipos de datos y que problemas pueden llegar a tener en su implementacion para tomarlo en cuenta, ademas de otras cosas similares.

---

## Firma

> Declaramos que entendemos y podemos explicar todo lo que entregamos,
> independientemente de las herramientas que hayamos utilizado.

| Nombre                          | Número de cuenta |
| -----------------------         | ---------------- |
| Gustavo Botello Salcido         | 323177308        |
| Aarón Cruz Escobar              | 323306287        |
| Omar Díaz Aguilar               | 322012628        |
| Lizeth Suemy Esquivel Izquierdo | 323333742        |
| Aranza López Juárez             | 318363550        |
| Alfonso Góngora Barroso         | 323273888        |
| Emmanuel Quirino Roman          | 323030173        |
