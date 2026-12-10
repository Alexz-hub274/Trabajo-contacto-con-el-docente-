# Juego del Ahorcado Educativo mediante Python

![Universidad Internacional del Ecuador](evidencias/uide_marca.png)

**Proyecto integrador: El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas**

- **Universidad:** Universidad Internacional del Ecuador (UIDE)
- **Integrante:** Luis Alejandro Naranjo Orellana
- **Carrera:** Ciencia de Datos
- **Asignatura:** Lógica de Programación
- **Docente:** Mónica Patricia Salazar Tapia
- **Fecha de entrega:** 11 de diciembre de 2026

## 1. Introducción

Las nuevas tecnologías han transformado la manera en que las personas acceden a la información y adquieren conocimientos. En la educación, las aplicaciones informáticas pueden complementar los métodos tradicionales mediante actividades interactivas.

Este proyecto desarrolla una versión educativa del Juego del Ahorcado en Python, incorporando preguntas, categorías, niveles de dificultad, puntuaciones y estadísticas. Su elaboración integra los conocimientos de las cuatro unidades de Lógica de Programación, desde la identificación del problema hasta la implementación de una solución funcional.

## 2. Descripción del problema

Los métodos de repaso basados únicamente en la lectura y la memorización pueden resultar repetitivos. El ahorcado tradicional permite identificar palabras, pero no siempre relaciona las respuestas con conocimientos específicos.

Se propone incorporar preguntas orientadoras para que el jugador pueda recurrir a sus conocimientos previos al descubrir la palabra secreta. La aplicación utiliza una interfaz de consola y mantiene un alcance adecuado para los contenidos de la asignatura.

## 3. Objetivo del sistema

Desarrollar un Juego del Ahorcado Educativo mediante Python, aplicando los conocimientos de las cuatro unidades de Lógica de Programación para combinar el entretenimiento con la práctica interactiva de conocimientos.

### Objetivos específicos

- Diseñar el funcionamiento mediante diagramas de casos de uso, arquitectura y flujo.
- Implementar las funcionalidades mediante estructuras lógicas, funciones y estructuras de datos.
- Incorporar preguntas educativas, categorías, dificultades y seguimiento del desempeño.
- Analizar los resultados, implicaciones y limitaciones del software.
- Reflexionar sobre el impacto de la tecnología en el desarrollo de soluciones educativas.

## 4. Planificación del proyecto

El desarrollo se organiza en ocho semanas, desde la selección del problema hasta la integración, pruebas y presentación final. El cronograma detallado se encuentra en el archivo [Cronograma de actividades](Cronograma_Ahorcado.xlsx).

## 5. Descripción de funcionalidades

- Menú principal: jugar, consultar instrucciones, visualizar estadísticas y salir.
- Tres categorías: tecnología, animales y cultura general.
- Tres niveles: fácil, intermedio y difícil.
- Banco de 27 palabras con preguntas educativas y selección aleatoria.
- Seis intentos por partida y representación progresiva del ahorcado mediante caracteres ASCII.
- Validación de entradas inválidas y letras repetidas sin penalización.
- Detección automática de victoria o derrota.
- Puntuación, estadísticas acumuladas durante la sesión y opción de reiniciar o regresar al menú.

### Instrucciones del juego

![Reglas mostradas por el programa](evidencias/figura_10_instrucciones.png)

*Salida real de la función de instrucciones, reproducida en formato visual.*

## 6. Relación con los contenidos de la asignatura

### Unidad 1. Resolución de problemas y entorno de desarrollo

Se identificó la problemática, se definieron los objetivos y se dividió el funcionamiento en tareas: seleccionar una palabra, recibir letras, comprobar entradas, actualizar intentos y determinar resultados. Visual Studio Code permitió escribir y revisar el código.

### Unidad 2. Manejo de datos, algoritmos y diagramas de flujo

Se utilizaron variables, tipos de datos, operadores y algoritmos para representar el estado del juego. Los diagramas permitieron organizar la secuencia de instrucciones antes de programarla.

```python
intentos = INTENTOS_TOTALES
oculta = ['_'] * len(palabra)
usadas = []
```

### Unidad 3. Lógica de programación

Las estructuras `if`, `elif` y `else` permiten tomar decisiones. Los bucles `while` mantienen activa la partida y el menú, mientras que `for` permite recorrer las letras y revelar sus posiciones.

```python
if letra in palabra:
    revelar_letra(palabra, oculta, letra)
else:
    intentos = intentos - 1
```

### Unidad 4. Estructuras de datos y funciones

Las listas almacenan letras utilizadas y posiciones ocultas; las tuplas representan opciones y pares de palabras y preguntas; los diccionarios organizan el banco de contenidos, los multiplicadores y las estadísticas. Las funciones separan responsabilidades y permiten reutilizar instrucciones.

```python
MULTIPLICADORES = {'Fácil': 1, 'Intermedio': 2, 'Difícil': 3}
```

## 7. Explicación del sistema desarrollado

### 7.1. Diseño y diagramas

#### Diagrama de casos de uso

Representa las interacciones del jugador con el sistema: iniciar partidas, elegir opciones, ingresar letras, consultar estadísticas y finalizar el juego. El sistema valida las entradas, actualiza el estado y determina los resultados.

![Diagrama de casos de uso](diagramas/01_casos_de_uso.png)

#### Arquitectura por capas

El programa se encuentra en un único archivo Python, organizado conceptualmente en tres capas:

- **Presentación:** menú, preguntas, palabra oculta, dibujo ASCII, mensajes y estadísticas.
- **Lógica de negocio:** configuración, validación, reglas, intentos y puntuación.
- **Datos:** banco de preguntas, categorías, dificultades, multiplicadores y estado de la sesión.

![Arquitectura por capas](diagramas/02_arquitectura.png)

#### Diagrama de flujo 1. Inicio y configuración

Inicializa el programa, presenta el menú, solicita categoría y dificultad, selecciona una palabra aleatoria y prepara los seis intentos y la palabra oculta.

![Inicio y configuración](diagramas/03_flujo_inicio.png)

#### Diagrama de flujo 2. Desarrollo de la partida

Recibe y normaliza la letra, valida su formato y comprueba si ya fue utilizada. Si es correcta, revela sus posiciones; si es incorrecta, descuenta un intento. El proceso continúa hasta la victoria o derrota.

![Desarrollo de la partida](diagramas/04_flujo_desarrollo.png)

#### Diagrama de flujo 3. Finalización y reinicio

Registra el resultado, calcula los puntos, actualiza las estadísticas y permite iniciar otra partida o regresar al menú.

![Finalización y reinicio](diagramas/05_flujo_finalizacion.png)

### 7.2. Desarrollo del código

Se utilizó Python 3, Visual Studio Code, PlantUML, PlantText, Mermaid y GitHub. El módulo estándar `random` selecciona palabras aleatoriamente. La constante `INTENTOS_TOTALES` establece seis intentos y el diccionario `BANCO` organiza los contenidos.

| Función | Responsabilidad |
|---|---|
| `dibujar_ahorcado()` | Representar los errores mediante ASCII. |
| `mostrar_estado()` | Mostrar pregunta, palabra, intentos y letras usadas. |
| `instrucciones()` | Explicar las reglas. |
| `mostrar_estadisticas()` | Mostrar resultados acumulados. |
| `normalizar()` | Uniformar las entradas. |
| `validar_letra()` | Comprobar formato y repeticiones. |
| `elegir_opcion()` | Controlar las opciones del menú. |
| `configurar_partida()` | Seleccionar categoría, dificultad, palabra y pregunta. |
| `revelar_letra()` | Descubrir las posiciones acertadas. |
| `jugar()` | Controlar la partida. |
| `registrar_resultado()` | Calcular puntos y actualizar estadísticas. |
| `main()` | Coordinar el menú y la continuidad del programa. |

### 7.3. Ejecución y reglas

Se requiere Python 3 y una terminal. No se necesitan bibliotecas externas. Desde la carpeta del repositorio, ejecutar:

```bash
python ahorcado.py
```

El jugador selecciona una categoría y dificultad, lee la pregunta e introduce una letra por turno. Solo una letra válida, incorrecta y no utilizada previamente descuenta un intento.

En caso de victoria, la puntuación se calcula mediante:

**Puntuación = (10 + intentos restantes) × multiplicador del nivel.**

Los multiplicadores son 1 para fácil, 2 para intermedio y 3 para difícil. Una derrota otorga cero puntos.

## 8. Análisis del software

### Evolución del programa

La versión inicial contenía tres palabras y las reglas básicas del ahorcado. La versión definitiva contiene 27 palabras, un incremento del 800 %, e incorpora preguntas, categorías, dificultades, validaciones, menú y estadísticas.

Ambas versiones conservan la mecánica fundamental del juego. Las tres categorías de la versión final comparten el mismo algoritmo, aunque difieren en su contenido. Esto permite ampliar el banco sin reescribir los procesos principales.

### Validación y retroalimentación

En las evidencias del informe, durante una partida con la palabra «perro», la letra `p` reveló una posición sin descontar intentos; la letra `z` redujo los intentos de seis a cinco. La repetición de `p` y la entrada `12` generaron advertencias sin penalización adicional.

El patrón identificado es que únicamente las letras válidas, incorrectas y nuevas descuentan intentos. Los mensajes y el dibujo permiten comunicar las consecuencias de las acciones. Desde el diseño de interacción, la pregunta orienta la búsqueda de la palabra, el contador hace visible el progreso y las advertencias distinguen un error de formato de un desacierto del juego. Estas características favorecen potencialmente la comprensión de las reglas, aunque su percepción por usuarios no ha sido medida directamente.

### Puntuación y síntesis

Con cuatro intentos restantes, una victoria otorgaría 14, 28 o 42 puntos según el nivel. Esto demuestra que conservar intentos incrementa la puntuación y que el nivel intermedio duplica la recompensa del fácil, mientras que el difícil la triplica.

Las evidencias registran una victoria con cinco intentos restantes y 15 puntos, seguida de una derrota con cero puntos. El resultado acumulado fue de dos partidas, una victoria, una derrota y 15 puntos.

La comparación de las versiones, los diagramas y el código identifica cuatro mejoras: ampliación de contenidos, mayor control de entradas, seguimiento del desempeño y mejor organización. Los resultados respaldan la viabilidad técnica, pero la puntuación no constituye una medición del aprendizaje.

### Patrones, diferencias y similitudes identificados

| Aspecto | Patrón o similitud | Diferencia e interpretación |
|---|---|---|
| Versiones | Ambas mantienen la búsqueda de letras y seis intentos. | La versión final incorpora preguntas, validación y seguimiento, ampliando el propósito educativo. |
| Entradas | Todas pasan por la validación antes de modificar el estado. | Un acierto revela posiciones; un desacierto nuevo consume un intento; una entrada inválida o repetida no lo consume. |
| Categorías y niveles | Comparten el algoritmo y las reglas de victoria y derrota. | Cambian los contenidos y los multiplicadores, sin modificar el número inicial de intentos. |
| Resultados | Toda partida finalizada actualiza las estadísticas. | Una victoria suma puntos; una derrota registra el resultado sin recompensa. |

En conjunto, la evidencia muestra que el diseño separa las reglas de los contenidos, protege al jugador frente a entradas inválidas y ofrece información inmediata sobre sus acciones. Esta síntesis permite identificar oportunidades de mejora en claridad, motivación y seguimiento del progreso, sin atribuir opiniones no recogidas a los usuarios.

![Comparación de puntuaciones](evidencias/figura_12_puntuacion.png)

*Prueba controlada ejecutada sobre el código: cuatro intentos restantes y multiplicadores 1, 2 y 3. Cada cálculo utiliza estadísticas independientes.*

## 9. Resultados y evidencias de funcionamiento

### Configuración e inicio

El menú permite seleccionar una categoría y dificultad. El sistema presenta una pregunta, la palabra oculta y los seis intentos iniciales.

![Selección de opciones](evidencias/figura_11_configuracion.png)

*Salida de una prueba controlada de configuración con opciones predefinidas.*

![Configuración e inicio](evidencias/figura_6.png)

### Desarrollo y validación

El estado se actualiza después de cada letra válida y se muestran advertencias ante entradas inválidas o repetidas.

![Desarrollo y validación](evidencias/figura_7.png)

### Victoria

La partida ganada registra 15 puntos con cinco intentos restantes en el nivel fácil.

![Victoria y puntuación](evidencias/figura_8.png)

### Derrota

Al agotarse los intentos, se revela la palabra y se registra la derrota sin sumar puntos.

![Derrota y estadísticas](evidencias/figura_9.png)

## 10. Implicaciones, limitaciones y mejoras futuras

El sistema puede utilizarse como recurso complementario de repaso. Su organización facilita incorporar contenidos de otras asignaturas y su ejecución local no requiere solicitar datos personales.

| Limitación | Implicación y mejora propuesta |
|---|---|
| Interfaz de consola | Limita la presentación visual; incorporar una interfaz gráfica. |
| Banco de 27 palabras | Puede resultar insuficiente en sesiones prolongadas; ampliar contenidos. |
| Selección aleatoria | Puede repetir preguntas; controlar las palabras utilizadas. |
| Estadísticas temporales | Se pierden al cerrar el programa; incorporar almacenamiento permanente. |
| Dificultad fija | No se adapta al desempeño; implementar niveles adaptativos. |
| Normalización sin tildes | Limita la práctica ortográfica; incorporar reglas específicas de ortografía. |
| Ausencia de evaluación pedagógica | No permite confirmar mejoras en aprendizaje o motivación; realizar evaluaciones con usuarios. |

## 11. Conclusiones

El desarrollo del Juego del Ahorcado Educativo permitió integrar los conocimientos de las cuatro unidades en una solución informática funcional. La incorporación de preguntas, categorías, dificultades, validaciones y estadísticas amplió las posibilidades de la versión inicial.

Las evidencias muestran la coherencia entre el diseño y el funcionamiento del programa. La estructura del banco de preguntas permite adaptar la solución a otras áreas, como matemáticas o ciencias naturales, sin modificar completamente el algoritmo. Su efectividad pedagógica deberá comprobarse mediante futuras evaluaciones.

## 12. Reflexión sobre el impacto de la tecnología

La elaboración de este proyecto me permitió comprender que desarrollar software implica identificar un problema, organizar ideas, diseñar una solución y comprobar su funcionamiento. Los conocimientos adquiridos en cada unidad permitieron mejorar progresivamente el programa.

La tecnología puede complementar la educación mediante actividades interactivas. Las preguntas, la retroalimentación y las puntuaciones incorporan elementos de juego a una actividad de repaso. El programa puede ejecutarse localmente, sin conexión permanente a internet y sin solicitar información personal.

Considero que una solución informática no necesita ser excesivamente compleja para responder a una necesidad concreta. Este proyecto constituye una base para continuar mi formación y desarrollar herramientas tecnológicas más completas, funcionales y responsables.

---
Proyecto académico desarrollado para la Universidad Internacional del Ecuador (UIDE).
