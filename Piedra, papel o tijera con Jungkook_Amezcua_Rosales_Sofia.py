#Nombre del juego: Piedra, Papel o Tijera con Jungkook
#Alumna: Sofia Amezcua Rosales
#Fecha de inicio: 25/11/2026
print ("---- Juego de Piedra, Papel o Tijera con Jungkook ----")

"""Descripción:
    Juegas contra Jungkook, el personaje que representa a la computadora.
    Empiezas con 3 vidas y 0 puntos. Cada victoria suma 10 puntos y cada derrota resta 1 vida. Ganas al llegar a 30 puntos y pierdes si tus
    vidas llegan a 0."""

"""Librerías estándar usadas:
    - random:  Jungkook elige su jugada y sus frases al azar.
    - time:    Pausas cortas (time.sleep) para dar suspenso a cada ronda.
    - os:      Realiza la ruta de la carpeta "imagenes" junto a este archivo y revisa que cada imagen exista antes de mostrarla.
    - tkinter: Abre una ventanita temporal para mostrar imágenes (PNG o GIF)."""

"""Imágenes (carpeta "imagenes", al lado de este archivo):
    jungkook_bienvenida.png, jungkook_gana.png, jungkook_pierde.png,
    jungkook_empate.png, piedra.png, papel.png, tijera.png,
    final_victoria.png, final_derrota.png
    Si falta alguna imagen, el juego sigue funcionando sin mostrarla."""

#Primero se importan las librerias (En este caso la librerias que ya vienen incluidas en el mismo Python)

import os                   #Arma la ruta de la carpeta "imagenes" junto a este archivo y revisa que cada imagen exista antes de mostrarla.
import random               #Jungkook elige su jugada y sus frases al azar.
import time                 #Pausas cortas (time.sleep) para dar suspenso a cada ronda.
import tkinter as tk        #Abre una ventanita temporal para mostrar imágenes (PNG o GIF).

#Creamos y definimos las opciones
def crear_opciones ():
    """Regresa la lista con las jugadas posibles del juego."""
    return ["Piedra", "Papel", "Tijera"]

#Creamos una matriz con las reglas
def crear_matriz_reglas ():
    """ 
    Regresa una matriz 3x3 con los resultados posibles.
    Filas = jugada del jugador, columnas = jugada de Jungkook.
    Valores: 1 = gana el jugador, -1 = pierde el jugador, 0 = empate.
    Orden de jugadas: Piedra, Papel, Tijera.
    """
    return [
        [0, -1, 1],     #Piedra: empata con Piedra, pierde con Papel, gana a Tijera
        [1, 0, -1],     #Papel:  gana a Piedra, empata con Papel, pierde con Tijera
        [-1, 1, 0],     #Tijera: pierde con Piedra, gana a Papel, empata con Tijera
    ]

#Definimos la carpeta con las imagenes
def carpeta_imagenes ():
    """Regresa la ruta de la carpeta 'imagenes' que está junto a este archivo."""
    carpeta_del_programa = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(carpeta_del_programa, "imagenes")

#Creamos la variables de los mensajes de Jungkook
def jungkook_dice (mensaje):
    """Imprime un mensaje con el nombre del personaje."""
    print(f"Jungkook: {mensaje}")

#Definimos las frases que Jungkook dira durante la partida
def frase_jungkook(situacion):
    """
    Regresa una frase al azar de Jungkook según la situación:
    'gana' (Jungkook gana la ronda), 'pierde' o 'empate'.
    """
    if situacion == "gana":
        frases = ["¡Punto para mi!", "¡Ja, Te gané esta vez", "Jeje, que suerte tengo"]
    elif situacion == "pierde":
        frases = ["¡Wow, me ganaste!", "¡Buena jugada!", "¡Revancha, quiero revancha!"]
    else:
        frases = ["¡Pensamos igual!", "¡Empate! Otra vez.", "¿Nos leimos la mente?"]
    return random.choice(frases)

#Se define la variable de donde se encuentran las imagenes que se mostraran durante el juego y cuanto tiempo duraran en pantalla.
def mostrar_imagen (carpeta, nombre_archivo, segundos=2):
    """
    Muestra una imagen de la carpeta en una ventana que se cierra sola.
    Regresa True si se pudo mostrar y False si no existe o no se pudo abrir.
    El juego nunca se detiene por un problema con una imagen.
    """
    ruta = os.path.join(carpeta, nombre_archivo)
    if not os.path.exists(ruta):
        return False

    ventana = None
    try:
        ventana = tk.Tk()
        ventana.title("Jungkook")
        ventana.attributes("-topmost", True)
        imagen = tk.PhotoImage(file=ruta)

        #Si la imagen es muy grande, se reduce aun máximo de 400 px
        mayor_lado = max(imagen.width(), imagen.height())
        factor = (mayor_lado + 699) // 700
        if factor > 1:
            imagen = imagen.subsample(factor)

        etiqueta = tk.Label(ventana, image=imagen)
        etiqueta.image = imagen  #Evita que Python borre la imagen
        etiqueta.pack()

        ventana.after(int(segundos * 1000), ventana.destroy)
        ventana.mainloop()
        return True
    except tk.TclError:
        if ventana is not None:
            ventana.destroy()
        return False

#Se agregan mas definiciones de "si" o "no" y se crea una opcion si no se introduce una respuesta valida.
def pedir_si_no (mensaje):
    """
    Pregunta hasta recibir una respuesta válida de sí o no.
    Regresa True para sí y False para no. No distingue mayúsculas.
    """
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in ["si", "sí", "s"]:
            return True
        elif respuesta in ["no", "n"]:
            return False
        print ("Respuesta no válida. Escirbe 'Si' o 'No'.")

#Se definen las reglas que Jungkook dira al inicio del juego
#Por lo que estoy entendiendo, las frases se realizan despues y no al inicio, y se juntan con las variables
def mostrar_reglas(opciones, matriz, vidas, meta, puntos_por_victoria):
    """Jungkook explica las reglas, la forma de ganar y la forma de perder."""
    jungkook_dice("¡Ok! Estas son las reglas:")
    print(f"- Comienzas con {vidas} vidas y 0 puntos.")
    print(f"- Para GANAR debes llegar a {meta} puntos.")
    print(f"- Si tus vidas llegan a 0, PIERDES la partida.")
    print(f"- Cada victoria te suma {puntos_por_victoria} puntos, cada derrota te resta 1 vida.")
    print(f"- Si hay empate, no pasa nada y repetimos el turno.")
    print("\nJUGADAS:")
    for i in range(len(opciones)):
        print(f"  {i + 1}. {opciones[i]}")
    print(" 0. Salir de la partida")
    #Recorrido de la matriz con ciclos anidados
    print("\nTABLA DE RESULTADOS (fila = tú, columna = Jungkook):")
    encabezado = " " * 10
    for nombre in opciones:
        encabezado += f"{nombre:<9}"
    print(encabezado)
    for i in range(len(matriz)):
        fila = f"{opciones[i]:<10}"
        for j in range(len(matriz[i])):
            if matriz[i][j] == 1:
                simbolo = "Ganas"
            elif matriz[i][j] == -1:
                simbolo = "Pierdes"
            else:
                simbolo = "Empate"
            fila += f"{simbolo:<9}"
        print(fila)
    print("=" * 50)

#Definimos numeros limites y mensajes para cada vez que el usuario inserte un "dato erroneo"
def pedir_numero(mensaje, minimo, maximo):
    """
    Pide un número entero al usuario hasta que sea válido.
    Maneja texto vacío, letras y números fuera de rango.
    Regresa el número como entero.
    """
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            print("No escribiste nada. Intenta de nuevo.")
            continue
        if not texto.isdigit():
            print("Solo se permiten números")
            continue
        numero = int(texto)
        if numero < minimo or numero > maximo:
            print(f"Opción inexistente. Elige un número entre {minimo} y {maximo}.")
            continue
        return numero

def elegir_jungkook(opciones):
    """Regresa el índice de la jugada que elige Jungkook al azar."""
    return random.randrange(len(opciones))

def obtener_resultado (matriz, jugada_jugador, jugada_jungkook):
    """
    Consulta la matriz de reglas.
    Regresa 1 si gana el jugador, -1 si pierde y 0 si empatan.
    """
    return matriz [jugada_jugador][jugada_jungkook]

def calcular_efectividad(victorias, turnos):
    """Regresa el porcentaje de turnos ganados (O si aún no hay turnos)."""
    if turnos == 0:
        return 0.0
    return victorias / turnos * 100

def jugar_partida(opciones, matriz, carpeta, vidas_iniciales, meta, puntos_por_victoria):
    """
    Ejecuta una partida completa contra Jungkook.
    Regresa (puntos, vidas, turnos, victorias, abandono) al terminar.
    """
    puntos = 0
    vidas = vidas_iniciales
    turnos = 0
    victorias = 0
    abandono = False
                                    #Ciclo principal del juego
    while puntos < meta and vidas > 0:
        turnos += 1
        print(f"\n--- Turno {turnos} --- Puntos: {puntos}/{meta} | Vidas: {vidas}")
        for i in range (len(opciones)):
            print(f" {i + 1}. {opciones[i]}")
        eleccion = pedir_numero("Tu jugada (0 para salir): ", 0, len(opciones))

        if eleccion == 0:
            abandono = True
            break

        jugada_jugador = eleccion - 1
        jugada_jungkook = elegir_jungkook (opciones)

        for palabra in ["Piedra", "Papel", "Tijera"]:
            print(palabra + "...")
            time.sleep(0.4)          #Tiempo ente cada palabra para crear suspenso

        print(f"Tú: {opciones[jugada_jugador]} vs " f"Jungkook: {opciones[jugada_jungkook]}")
        mostrar_imagen(carpeta, opciones[jugada_jungkook].lower() + ".png", 1.5)
        resultado = obtener_resultado(matriz, jugada_jugador, jugada_jungkook)

        if resultado == 0:                           #Estructura de resultados (Frases que dice Jungkook y la imagen que se muestra segun la situacion)
            print("¡Empate! Se repite el turno.")
            jungkook_dice(frase_jungkook("empate"))
            mostrar_imagen(carpeta, "jungkook_empate.png", 1.5)
            turnos -= 1  # el empate no cuenta como turno jugado
            continue
        elif resultado == 1:
            puntos += puntos_por_victoria
            victorias += 1
            print(f"¡Ganaste la ronda! +{puntos_por_victoria} puntos.")
            jungkook_dice(frase_jungkook("pierde"))
            mostrar_imagen(carpeta, "jungkook_pierde.png", 1.5)
        else:
            vidas -= 1
            print("Perdiste la ronda. -1 vida.")
            jungkook_dice(frase_jungkook("gana"))
            mostrar_imagen(carpeta, "jungkook_gana.png", 1.5)

    return puntos, vidas, turnos, victorias, abandono

def mostrar_final(puntos, vidas, turnos, victorias, abandono, meta, carpeta):
    """Muestra el final de la partida: victoria, derrota o abandono"""
    print("\n" + "=" * 50)
    if abandono:
        jungkook_dice("¡Oh! ¿Te vas? Bueno, nos vemos luego.")
    elif puntos >= meta:
        jungkook_dice("¡Wow! ¡Me ganaste! Bien jugado. Ganare la proxima...")
        mostrar_imagen(carpeta, "final_victoria.png", 3)
    else:
        jungkook_dice("¡Ja! ¡Te quedaste sin vidas! Gane esta vez.")
        mostrar_imagen(carpeta, "final_derrota.png", 3)
    efectividad = calcular_efectividad(victorias, turnos)
    print(f"Puntos: {puntos} | Vidas restantes: {vidas} | Turnos: {turnos}")
    print(f"Efectividad: {efectividad:.1f}%")
    print("=" * 50)

#Despues de definir las variables para que el programa entienda que hacer, ahora le damos una organizacion para que lo ejecute de manera correcta
def main():
    """Organiza el programa: bienvenida, reglas y repetición de partidas."""
    opciones = crear_opciones()
    matriz = crear_matriz_reglas()
    carpeta = carpeta_imagenes()
    vidas_iniciales = 3
    meta = 30
    puntos_por_victoria = 10
    partidas = 0
    victorias_totales = 0

    jungkook_dice("¡Hola! Soy Jungkook ¿Quieres jugar piedra, papel o tijeras conmigo?")
    mostrar_imagen(carpeta, "jungkook_bienvenida.png", 2)
    jugando = pedir_si_no("(Si/No): ")

    if not jugando:
        jungkook_dice ("¿Oh? Bueno, no importa. Nos vemos después.")
        return

    mostrar_reglas(opciones, matriz, vidas_iniciales, meta, puntos_por_victoria)
    input("\nPresiona Enter para comenzar...")

    while jugando:
        partidas += 1
        puntos, vidas, turnos, victorias, abandono = jugar_partida(opciones, matriz, carpeta, vidas_iniciales, meta, puntos_por_victoria)
        mostrar_final(puntos, vidas, turnos, victorias, abandono, meta, carpeta)
        if puntos >= meta and not abandono:
            victorias_totales += 1
        jugando = pedir_si_no("\nJungkook: ¿Jugamos otra vez? (Si/No): ")

    jungkook_dice("¡Gracias por jugar conmigo!")
    print(f"Partidas: {partidas} | Veces ganadas: {victorias_totales}")

if __name__ == "__main__":
    main()

#Fecha de termino: 01/12/2026
#Yeeey, acabe el proyecto :]