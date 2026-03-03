import tkinter as tk
from tkinter import ttk

class Combo:
    def __init__(self, contenedor, opciones, x, y):
        self.var = tk.StringVar()
        self.combo = ttk.Combobox(
            contenedor,
            textvariable=self.var,
            values=opciones,
            state="readonly"
        )
        if opciones:
            self.var.set(opciones[0])
        self.combo.place(x=x, y=y, width=200)

    def obtener_texto(self):
        return self.var.get()