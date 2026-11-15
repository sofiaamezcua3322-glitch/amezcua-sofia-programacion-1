#Hola maestra, le dejo los codigos que utilice en cada ejercicio para que pueda copiar y pegarlos en la pagina y compruebe que funcionan :)

#Toothbrush    Pydle #259
r = range(5)
for x in r:
    for y in r:
        if (x==0 and y==0) or (x==0 and y==1):
            pydle(x, y, "🦷", "black")
        elif (x==1 and y<2):
            pydle(x, y, "", "blue")
        elif (x==2 and y<2) or (x==3 and y==0):
            pydle(x, y, "==", "white")
        elif (x+y)==4:
            pydle(x, y, "", "red")
        elif (x+y)==5:
            pydle(x, y, "", "orange")

#German Flag on Pole  Pydle #260
r = range(5)
for x in r:
    for y in r:
        s = y - 1 if x == 4 else y
        if x==0 and y==0: c = "yellow"
        elif x==0: c="brown"
        elif s==1: c="black"
        elif s==2: c="red"
        elif s==3: c="yellow"
        else: c="blue"
        pydle (x, y, "", c)
# En este ejercicio creamos una variable "s" que ajusta un cuadrito hacia abajo restandole 1 a "y" solo cuando en esa última columna.
#Tambien creamos una variable "c" que nos ayuda a asignar el color de cada cuadrito dependiendo de la posición en la que se encuentre.
#Perdon maestra, mi prima me ayudo a hacer este ejercicio porque no entendia xd

#X-Ray     Pydle #258
r = range(5)
for x in r:
    for y in r:
        if x == 2:
            pydle(x, y, "", "white")
        elif (x in (1, 3) and y in (1, 3)) or (x in (0, 4) and y in (2, 4)):      #Coordenadas exactas en de cada cuadrito azul para que los pinte
            pydle(x, y, "", "blue")
        else:
            pydle(x, y, "", "black")

#Potion     Pydle #159
r = range(5)
for x in r:
    for y in r:
        c, t = "blue", ""
        if x in (0,4) and y in (0,1,4): c="white"
        elif y==0: c="orange" if x==2 else "brown"
        elif 0 < x < 4 and y in (2, 3) or x==2 and y==1:
            c="purple"
            if x== y==2: t="🖤"
        pydle(x, y, t, c)

#Heart     Pydle #5
r = range(5)
for x in r:
    for y in r:
        c="red"
        if y==0 and x in(0,2,4) or y==3 and x in(0,4) or y==4 and x!=2: c="black"
        pydle (x, y, "", c)

    #Owl     Pydle #150
r = range(5)
for x in r:
    for y in r:
        c="black"
        if y==3 or (x in (1,3) and y in  (0,2)) or (x==2 and y==1):
            c="brown"
        elif x in (1,3) and y==1:
            c="yellow"
        elif (x==2 and y==2) or (x in (1,3) and y==4):
            c="orange"
        pydle(x, y, "", c)

    #Love letter     Pydle #239
r = range(5)
for x in r:
    for y in r:
        c, t = "white", ""
        
        if y == 4: 
            c = "black"
        elif y == 1 and x in (1, 3) or y == 2 and 0 < x < 4 or y == 3 and x == 2: 
            c = "red"
            
        if (x, y) in ((0, 0), (4, 3)): 
            t = "╲"
        if (x, y) in ((4, 0), (0, 3)): 
            t = "╱"
        pydle(x, y, t, c)