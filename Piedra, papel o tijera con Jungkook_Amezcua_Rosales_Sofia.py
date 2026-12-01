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