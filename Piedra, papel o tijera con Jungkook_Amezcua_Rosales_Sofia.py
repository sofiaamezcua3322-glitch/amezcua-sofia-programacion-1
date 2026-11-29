#Nombre del juego: Piedra, Papel o Tijera con Jungkook
#Alumna:Sofia Amezcua Rosales
#Fecha de inicio: 25/11/2026
print ("---- Juego de Piedra, Papel o Tijeras con Jungkook ----")
#Primero se importan las librerias (En este caso la libreria "random" y "time" que ya vienen incluidas en el mismo)
import random
import time

#26/11/2026
#Definimos reglas y bienvenida

print ("Hola, soy Jungkook. ¿Quieres jugar piedra, papel o tijeras conmigo?")
respuesta = input()
if respuesta == "Si":
    print ("¡Ok! Estas son las reglas")
    print ("- Comienzas con 3 vidas y 0 puntos.")
    print ("- Para GANAR el torneo debes llegar a 30 puntos.")
    print ("- Si tus vidas llegan a 0, PIERDES la partida.")
    print ("- Cada victoria te suma 10 puntos, cada derrota te resta 1 vida")
elif respuesta == "No":
    print ("¿Oh? Bueno, nos vemos despues")