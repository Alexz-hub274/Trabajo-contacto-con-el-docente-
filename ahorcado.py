# Juego del Ahorcado
# Proyecto integrador de Lógica de Programación
import random

INTENTOS_TOTALES = 6
BANCO = {'Tecnología': {'Fácil': [('teclado', '¿Qué dispositivo utilizamos para escribir en una computadora?'),
                          ('raton', '¿Qué dispositivo permite mover el cursor con la mano?'),
                          ('robot', '¿Qué máquina programable puede realizar tareas automáticamente?')],
                'Intermedio': [('python', '¿Qué lenguaje de programación estamos estudiando?'),
                               ('variable',
                                '¿Cómo se llama un espacio con nombre donde almacenamos un valor?'),
                               ('internet', '¿Cómo se llama la red mundial que conecta computadoras?')],
                'Difícil': [('algoritmo',
                             '¿Cómo se llama una secuencia ordenada de instrucciones para resolver un '
                             'problema?'),
                            ('compilador',
                             '¿Qué programa traduce código fuente a otro lenguaje antes de ejecutarlo?'),
                            ('depuracion',
                             '¿Cómo se llama el proceso de identificar y corregir errores del código?')]},
 'Animales': {'Fácil': [('gato', '¿Qué animal doméstico maúlla?'),
                        ('perro', '¿Qué animal doméstico ladra?'),
                        ('vaca', '¿Qué animal de granja muge?')],
              'Intermedio': [('jirafa', '¿Cuál es el animal terrestre más alto del mundo?'),
                             ('delfin', '¿Qué mamífero marino es conocido por sus saltos y ecolocalización?'),
                             ('tortuga', '¿Qué reptil tiene un caparazón protector?')],
              'Difícil': [('ornitorrinco',
                           '¿Qué mamífero australiano pone huevos y tiene pico parecido al de un pato?'),
                          ('rinoceronte', '¿Qué gran mamífero tiene uno o dos cuernos sobre el hocico?'),
                          ('camaleon',
                           '¿Qué reptil tiene ojos móviles independientes y puede cambiar de color?')]},
 'Cultura general': {'Fácil': [('quito', '¿Cuál es la capital de Ecuador?'),
                               ('marte', '¿Qué planeta es conocido como el planeta rojo?'),
                               ('luna', '¿Cuál es el satélite natural de la Tierra?')],
                     'Intermedio': [('pacifico', '¿Cuál es el océano más extenso del planeta?'),
                                    ('museo',
                                     '¿En qué institución se conservan y exhiben colecciones históricas o '
                                     'artísticas?'),
                                    ('ecuador', '¿En qué país se encuentran las islas Galápagos?')],
                     'Difícil': [('astronomia', '¿Qué ciencia estudia los astros y el universo?'),
                                 ('arqueologia',
                                  '¿Qué disciplina estudia sociedades antiguas mediante sus restos '
                                  'materiales?'),
                                 ('democracia',
                                  '¿Qué sistema político se basa en la participación y soberanía del '
                                  'pueblo?')]}}
DIFICULTADES = ('Fácil', 'Intermedio', 'Difícil')
MULTIPLICADORES = {'Fácil': 1, 'Intermedio': 2, 'Difícil': 3}

# CAPA DE PRESENTACIÓN

def dibujar_ahorcado(errores):
    cabeza = 'O' if errores >= 1 else ' '
    cuerpo = '|' if errores >= 2 else ' '
    brazo_izq = '/' if errores >= 3 else ' '
    brazo_der = '\\' if errores >= 4 else ' '
    pierna_izq = '/' if errores >= 5 else ' '
    pierna_der = '\\' if errores >= 6 else ' '
    print('  +---+')
    print('  |   |')
    print('  ' + cabeza + '   |')
    print(' ' + brazo_izq + cuerpo + brazo_der + '  |')
    print(' ' + pierna_izq + ' ' + pierna_der + '  |')
    print('      |')
    print('=========')


def mostrar_estado(oculta, intentos, usadas, pregunta):
    print('\n' + '-' * 42)
    dibujar_ahorcado(INTENTOS_TOTALES - intentos)
    print('Pregunta:', pregunta)
    print('Palabra:', ' '.join(oculta).upper())
    print('Intentos restantes:', intentos)
    print('Letras utilizadas:', ', '.join(usadas) if usadas else 'Ninguna')


def instrucciones():
    print('\nAdivina la palabra ingresando una letra por turno.')
    print('Lee la pregunta para descubrir la palabra secreta.')
    print('Tienes seis intentos. Solo los errores nuevos descuentan intentos.')
    print('Las palabras se escriben sin tildes; se admite la ñ.')
    print('Las entradas inválidas o repetidas no descuentan intentos.')
    print('Victoria: (10 + intentos restantes) x multiplicador del nivel.')
    print('Derrota: 0 puntos. Las estadísticas duran toda la sesión.')


def mostrar_estadisticas(stats):
    print('\n--- ESTADÍSTICAS DE LA SESIÓN ---')
    print('Partidas:', stats['partidas'])
    print('Victorias:', stats['victorias'])
    print('Derrotas:', stats['derrotas'])
    print('Puntos acumulados:', stats['puntos'])

# CAPA DE LÓGICA DE NEGOCIO

def normalizar(texto):
    texto = texto.strip().lower()
    for vocal, reemplazo in [('á','a'),('é','e'),('í','i'),('ó','o'),('ú','u'),('ü','u')]:
        texto = texto.replace(vocal, reemplazo)
    return texto


def validar_letra(letra, usadas):
    if len(letra) != 1 or letra not in 'abcdefghijklmnñopqrstuvwxyz':
        return 'Ingresa una sola letra válida.'
    if letra in usadas:
        return 'Ya utilizaste esa letra.'
    return ''


def elegir_opcion(titulo, opciones):
    while True:
        print('\n' + titulo)
        for i in range(len(opciones)):
            print(str(i + 1) + '.', opciones[i])
        entrada = input('Selecciona una opción: ').strip()
        for i in range(len(opciones)):
            if entrada == str(i + 1):
                return opciones[i]
        print('Opción inválida. Intenta nuevamente.')


def configurar_partida():
    categoria = elegir_opcion('CATEGORÍA', list(BANCO))
    dificultad = elegir_opcion('DIFICULTAD', DIFICULTADES)
    palabra, pregunta = random.choice(BANCO[categoria][dificultad])
    return categoria, dificultad, palabra, pregunta


def revelar_letra(palabra, oculta, letra):
    for i in range(len(palabra)):
        if palabra[i] == letra:
            oculta[i] = letra


def jugar(palabra, categoria, dificultad, pregunta):
    # DF1: inicializar la partida
    intentos = INTENTOS_TOTALES
    oculta = ['_'] * len(palabra)
    usadas = []
    print('\nCategoría:', categoria, '| Nivel:', dificultad)
    mostrar_estado(oculta, intentos, usadas, pregunta)
    # DF2: desarrollo y control
    while True:
        letra = normalizar(input('Ingresa una letra: '))
        error = validar_letra(letra, usadas)
        if error != '':
            print(error)
            continue
        usadas.append(letra)
        if letra in palabra:
            revelar_letra(palabra, oculta, letra)
            print('¡Bien! La letra', letra.upper(), 'está en la palabra.')
        else:
            intentos = intentos - 1
            print('Esa letra no está en la palabra.')
        mostrar_estado(oculta, intentos, usadas, pregunta)
        if '_' not in oculta:
            return True, intentos
        if intentos == 0:
            return False, intentos


def registrar_resultado(stats, victoria, intentos, dificultad, palabra):
    # DF3: resultados y continuidad
    puntos = 0
    stats['partidas'] += 1
    if victoria:
        stats['victorias'] += 1
        puntos = (10 + intentos) * MULTIPLICADORES[dificultad]
        print('\n¡Victoria!')
    else:
        stats['derrotas'] += 1
        print('\nDerrota. Se agotaron los intentos.')
    stats['puntos'] += puntos
    print('La palabra era:', palabra)
    print('Puntos de la partida:', puntos)
    mostrar_estadisticas(stats)


def main():
    stats = {'partidas': 0, 'victorias': 0, 'derrotas': 0, 'puntos': 0}
    while True:
        print('\n' + '=' * 42)
        print('       JUEGO DEL AHORCADO')
        print('=' * 42)
        opcion = elegir_opcion('MENÚ PRINCIPAL', ('Jugar', 'Instrucciones', 'Estadísticas', 'Salir'))
        if opcion == 'Jugar':
            while True:
                categoria, dificultad, palabra, pregunta = configurar_partida()
                victoria, intentos = jugar(palabra, categoria, dificultad, pregunta)
                registrar_resultado(stats, victoria, intentos, dificultad, palabra)
                if elegir_opcion('¿Deseas jugar nuevamente?', ('Sí', 'No')) == 'No':
                    break
        elif opcion == 'Instrucciones':
            instrucciones()
        elif opcion == 'Estadísticas':
            mostrar_estadisticas(stats)
        else:
            print('¡Gracias por jugar!')
            break


if __name__ == '__main__':
    main()
