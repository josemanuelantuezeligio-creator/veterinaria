import tkinter as tk
from PIL import Image, ImageTk
import os

class Imagen:
    def __init__(self, contenedor, ruta, x, y, ancho=None, alto=None):
        # Obtener ruta absoluta basada en el archivo principal
        base_dir = os.path.dirname(os.path.abspath(__file__))
        ruta_completa = os.path.join(base_dir, "..", ruta)

        img = Image.open(ruta_completa)

        if ancho and alto:
            img = img.resize((ancho, alto))

        self.foto = ImageTk.PhotoImage(img)
        self.label = tk.Label(contenedor, image=self.foto, bg="#e8f5e9")
        self.label.image = self.foto  # Evita que se borre de memoria
        self.label.place(x=x, y=y)