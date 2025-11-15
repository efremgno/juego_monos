import tkinter as tk
from PIL import Image, ImageTk
import pyautogui
import math

# Configuración
VELOCIDAD = 0.1  # velocidad del mono (0 < VELOCIDAD ≤ 1)

# Crear ventana principal
root = tk.Tk()
root.overrideredirect(True)  # Quita bordes
root.attributes('-topmost', True)  # Siempre encima
root.attributes('-transparentcolor', 'white')  # Fondo transparente
root.config(bg='white')  # Color que será transparente

# Cargar imagen del mono
ancho, alto = 100, 100
image = Image.open("mono.png")
image = image.resize((ancho, alto), Image.Resampling.LANCZOS)
photo = ImageTk.PhotoImage(image)

# Crear etiqueta para mostrar el mono
label = tk.Label(root, image=photo, bg='white')
label.pack()

# Posición inicial del mono
mono_x, mono_y = 100, 100

# Función para mover el mono
def mover_mono():
    global mono_x, mono_y
    mouse_x, mouse_y = pyautogui.position()

    # Calcular vector hacia el cursor
    dx = mouse_x - mono_x - (ancho/2)
    dy = mouse_y - mono_y - (alto/2)

    # Normalizar vector y aplicar velocidad
    distancia = math.hypot(dx, dy)
    if distancia > 1:  # Evita división por cero
        dx /= distancia
        dy /= distancia
        mono_x += dx * distancia * VELOCIDAD
        mono_y += dy * distancia * VELOCIDAD

    # Mover ventana a la nueva posición
    root.geometry(f"+{int(mono_x)}+{int(mono_y)}")

    # Repetir la función después de 10 ms
    root.after(10, mover_mono)

# Iniciar movimiento
mover_mono()

# Ejecutar la ventana
root.mainloop()
