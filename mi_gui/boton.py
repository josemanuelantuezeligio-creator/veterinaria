# Proyecto_Veterinaria/mi_gui/boton.py
import tkinter as tk

class Boton:
    def __init__(self, contenedor, texto, comando, x, y, plano=False):
        if plano:
            self.boton = tk.Button(
                contenedor,
                text=texto,
                fg="blue",
                bg="#e8f5e9",
                bd=0,
                cursor="hand2",
                command=comando
            )
        else:
            self.boton = tk.Button(
                contenedor,
                text=texto,
                font=("Arial", 12, "bold"),
                bg="#4caf50",
                fg="white",
                command=comando
            )

        self.boton.place(x=x, y=y, width=200, height=30)