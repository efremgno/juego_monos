import tkinter as tk
from PIL import Image, ImageTk
import pyautogui
import math
import random

# Configuración
VELOCIDAD = 0.01  # velocidad del mono (0 < VELOCIDAD ≤ 1)
ANCHO, ALTO = 100, 100  # tamaño del mono

# Ventana principal invisible (contenedor)
root = tk.Tk()
root.withdraw()  # Oculta la ventana principal

# Cargar imagen del mono y redimensionar
image = Image.open("mono.png")
image = image.resize((ANCHO, ALTO), Image.Resampling.LANCZOS)
photo = ImageTk.PhotoImage(image)

def crearMono():
    # 1. Crear ventana Toplevel para el mono
    mono_win = tk.Toplevel(root)
    mono_win.overrideredirect(True)  # Quita bordes
    mono_win.attributes('-topmost', True)  # Siempre encima
    mono_win.attributes('-transparentcolor', 'white')  # Fondo transparente
    mono_win.config(bg='white')  # Fondo que será transparente

    # 2. Crear label con la imagen
    label = tk.Label(mono_win, image=photo, bg='white')
    label.pack()

    # 3. Generar spawn aleatorio
    screen_width, screen_height = pyautogui.size()
    mono_x = random.randint(0, screen_width - ANCHO)
    mono_y = random.randint(0, screen_height - ALTO)
    mono_win.geometry(f"+{mono_x}+{mono_y}")

    # 4. Función para mover el mono hacia el cursor
    def mover_mono():
        nonlocal mono_x, mono_y
        mouse_x, mouse_y = pyautogui.position()

        dx = mouse_x - mono_x - (ANCHO / 2)
        dy = mouse_y - mono_y - (ALTO / 2)

        distancia = math.hypot(dx, dy)
        if distancia > 12:
            desplazamiento = max(distancia * VELOCIDAD, 5)
            dx /= distancia
            dy /= distancia
            mono_x += dx * desplazamiento
            mono_y += dy * desplazamiento

        mono_win.geometry(f"+{int(mono_x)}+{int(mono_y)}")
        mono_win.after(10, mover_mono)

    # 5. Iniciar movimiento
    mover_mono()

crearMono()

# Ejecutar ventana principal
root.mainloop()
