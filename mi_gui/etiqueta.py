import tkinter as tk

class Etiqueta:
    def __init__(self, contenedor, texto, x, y):
        self.label = tk.Label(contenedor, text=texto, font=("Arial", 12), bg="#e8f5e9")
        self.label.place(x=x, y=y)