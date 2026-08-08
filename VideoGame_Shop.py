from tkinter import simpledialog
from tkinter import messagebox

class VideoJuego:
    def __init__(self, nombre, genero, precio):
        self.__nombre = nombre
        self.__genero = genero
        self.__precio = precio

    def informacion(self):
        mensaje = ""
        mensaje += f" - Nombre: {self.__nombre} | Genero: {self.__genero} | Precio: {self.__precio}\n"
        return mensaje 

def tienda():
    catalogo = []
    generos = {1: "Shooter", 2: "Moba", 3: "RPG", 4: "MMORPG", 5: "Gacha", 6: "Battleroyale"}
    
    validar = True
    while validar:
        nombre = simpledialog.askstring("Nombre","Digitar nombre del juego para añadir al catalogo: ").upper()
        if nombre is None or nombre.strip() == "":
            messagebox.showerror("Error", "No se ha digitado un nombre o se ha cancelado la accion, intentar nuevamente")
            break
        genero_opcion = simpledialog.askinteger("Genero","Digitar genero del juego para añadir al catalogo: \n1 - Shooter\n2 - Moba\n3 - RPG\n4 - MMORPG\n5 - Gacha\n6 - Battleroyale")
        if genero_opcion not in generos:
            messagebox.showerror("Error", "Genero digitado incorrecto o se ha cancelado la accion, intentar nuevamente")
            break
        genero = generos[genero_opcion]
        precio = simpledialog.askinteger("Precio","Digitar precio del juego para añadir al catalogo: ")
        if precio is None or precio <= 0:
            messagebox.showerror("Error", "Alguno de los datos fue digitado incorrectamente, intentar nuevamete")
            break
        else:
            messagebox.showinfo("Juego añadido", "El juego se ha añadido correctamente a la libreria")
            juego = VideoJuego(nombre, genero, precio)
            catalogo.append(juego)

        opcion = simpledialog.askinteger("Continuar","¿Desea añadir otro juego al catalogo?\n 1. SI | 2. NO\n")
        if opcion == 2:
            validar = False

    info = ""
    if not catalogo:
        info += f"El catalogo esta vacio"
    else:
        for juego in catalogo:
            info += f"{juego.informacion()}"
    messagebox.showinfo("Catalogo", info)

tienda()