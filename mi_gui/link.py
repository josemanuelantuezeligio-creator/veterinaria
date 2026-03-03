import tkinter as tk

class Link:
    def __init__(
        self,
        contenedor,
        texto,
        comando,
        y,
        color="#1e88e5",
        hover_color="#43a047",
        fuente=("Arial", 11, "underline")
    ):
        self.label = tk.Label(
            contenedor,
            text=texto,
            fg=color,
            bg=contenedor["bg"],
            font=fuente,
            cursor="hand2"
        )

        # Centrado horizontal
        self.label.place(relx=0.5, y=y, anchor="center")

        # Click
        self.label.bind("<Button-1>", lambda e: comando())

        # Hover
        self.label.bind("<Enter>", lambda e: self.label.config(fg=hover_color))
        self.label.bind("<Leave>", lambda e: self.label.config(fg=color))