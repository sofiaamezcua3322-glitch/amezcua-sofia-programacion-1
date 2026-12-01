#Nombre del juego: Piedra, Papel o Tijera con Jungkook
#Alumna:Sofia Amezcua Rosales
#Fecha de inicio: 25/11/2026
print ("---- Juego de Piedra, Papel o Tijera con Jungkook ----")

#Primero se importan las librerias (En este caso la libreria "random" y "time" que ya vienen incluidas en el mismo)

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
        factor = (mayor_lado + 399) // 400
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