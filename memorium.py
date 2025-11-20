import tkinter as tk
from PIL import Image, ImageTk
import random
import sys
import os

# Función para manejar rutas al usar PyInstaller
def ruta_recurso(rel_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, rel_path)
    return os.path.join(os.getcwd(), rel_path)

# Lista de imágenes de frente
cartas_frente = ["perro.png", "gato.png", "iguana.png", "mono.png", "loro.png"]
cartas = cartas_frente * 4  # 20 cartas (10 pares)
random.shuffle(cartas)

# Ventana principal
ventana = tk.Tk()
ventana.title("Juego de Memoria")

# Imagen reverso usando ruta_recurso
imagen_reverso = ImageTk.PhotoImage(Image.open(ruta_recurso("reverso.png")).resize((150, 150)))

# Estados iniciales
botones = []
estado = ["oculta"] * len(cartas)
primera = None
bloqueado = False

# Función para voltear carta
def voltear(indice):
    global primera, bloqueado

    if estado[indice] == "revelada" or bloqueado:
        return

    boton = botones[indice]
    imagen_frente = ImageTk.PhotoImage(Image.open(ruta_recurso(cartas[indice])).resize((150, 150)))
    boton.config(image=imagen_frente)
    boton.imagen_actual = imagen_frente

    if primera is None:
        primera = indice
    else:
        bloqueado = True
        if cartas[indice] == cartas[primera]:
            estado[indice] = "revelada"
            estado[primera] = "revelada"
            bloqueado = False
            primera = None
        else:
            ventana.after(500, esconder, indice, primera)
            primera = None

    # Mostrar pantalla de victoria si todas reveladas
    if estado.count("revelada") == len(cartas):
        ventana.after(500, mostrar_victoria)

# Función para ocultar cartas no coincidentes
def esconder(i1, i2):
    global bloqueado
    for i in [i1, i2]:
        botones[i].config(image=imagen_reverso)
        botones[i].imagen_actual = imagen_reverso
    bloqueado = False

# Pantalla de victoria
def mostrar_victoria():
    popup = tk.Toplevel()
    popup.title("¡Victoria!")
    popup.geometry("400x250")
    popup.resizable(False, False)

    titulo = tk.Label(popup, text="¡GANASTE!", font=("Arial", 28, "bold"), fg="green")
    titulo.pack(pady=(30, 10))

    subtitulo = tk.Label(popup, text="¿Quieres jugar de nuevo?", font=("Arial", 14))
    subtitulo.pack(pady=(0, 20))

    boton_si = tk.Button(popup, text="Sí", font=("Arial", 12), width=10, command=lambda: reiniciar_juego(popup))
    boton_si.pack(side="left", padx=40)

    boton_no = tk.Button(popup, text="No", font=("Arial", 12), width=10, command=ventana.quit)
    boton_no.pack(side="right", padx=40)

# Reiniciar el juego (versión básica)
def reiniciar_juego(popup):
    popup.destroy()
    ventana.destroy()
    os.system(f'python "{os.path.basename(__file__)}"')

# Crear los botones en cuadrícula
for i in range(len(cartas)):
    boton = tk.Button(ventana, image=imagen_reverso, command=lambda i=i: voltear(i))
    boton.imagen_actual = imagen_reverso
    boton.grid(row=i//5, column=i%5, padx=5, pady=5)
    botones.append(boton)

# Ejecutar la app
ventana.mainloop()
