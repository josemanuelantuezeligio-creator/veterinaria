import tkinter as tk

class CampoTexto:
    def __init__(self, contenedor, x, y, ocultar=False):
        self.entry = tk.Entry(contenedor, font=("Arial", 12), show="*" if ocultar else "")
        self.entry.place(x=x, y=y, width=200)

    def obtener_texto(self):
        return self.entry.get()