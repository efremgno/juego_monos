import tkinter as tk
from PIL import Image, ImageTk
import pyautogui
import math
import random

# Configuración
VELOCIDAD = 0.01
VELOCIDAD_MINIMA = 5
ANCHO, ALTO = 100, 100

# Ventana principal invisible (contenedor)
root = tk.Tk()
root.withdraw()

# Cargar imagen del mono y redimensionar
image = Image.open("mono.png")
image = image.resize((ANCHO, ALTO), Image.Resampling.LANCZOS)
photo = ImageTk.PhotoImage(image)

# Lista para guardar todos los monos (para poder controlarlos)
monos = []

class Mono:
    def __init__(self, velocidad=VELOCIDAD):
        self.velocidad = velocidad

        # Crear ventana Toplevel para el mono
        self.win = tk.Toplevel(root)
        self.win.overrideredirect(True)
        self.win.attributes('-topmost', True)
        self.win.attributes('-transparentcolor', 'white')
        self.win.config(bg='white')

        # Crear label con la imagen
        self.label = tk.Label(self.win, image=photo, bg='white')
        self.label.pack()

        # Spawn aleatorio
        screen_width, screen_height = pyautogui.size()
        self.x = random.randint(0, screen_width - ANCHO)
        self.y = random.randint(0, screen_height - ALTO)
        self.win.geometry(f"+{self.x}+{self.y}")

        # Bandera para evitar múltiples spawns instantáneos
        self.creado = False

        # Iniciar movimiento
        self.mover()

    def mover(self):
        mouse_x, mouse_y = pyautogui.position()
        dx = mouse_x - self.x - (ANCHO / 2)
        dy = mouse_y - self.y - (ALTO / 2)

        distancia = math.hypot(dx, dy)
        if distancia > 12:
            desplazamiento = max(distancia * self.velocidad, VELOCIDAD_MINIMA)
            dx /= distancia
            dy /= distancia
            self.x += dx * desplazamiento
            self.y += dy * desplazamiento

        self.win.geometry(f"+{int(self.x)}+{int(self.y)}")

        # Comprobar si toca el cursor
        if distancia <= 50 and not self.creado:
            Mono()  # Crear un nuevo mono
            self.creado = True  # Evitar múltiples spawns instantáneos

        # Repetir cada 10 ms
        self.win.after(10, self.mover)


# Crear el primer mono
primer_mono = Mono()
monos.append(primer_mono)

# Ejecutar ventana principal
root.mainloop()
