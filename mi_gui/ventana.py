import tkinter as tk

class Ventana:
    def __init__(self, titulo="Aplicación", ancho=400, alto=300, padre=None):
        self.root = tk.Toplevel(padre) if padre else tk.Tk()
        self.root.title(titulo)
        self.root.configure(bg="#e8f5e9")
        self.centrar(ancho, alto)

    def centrar(self, ancho, alto):
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw // 2) - (ancho // 2)
        y = (sh // 2) - (alto // 2)
        self.root.geometry(f"{ancho}x{alto}+{x}+{y}")

    def iniciar(self):
        self.root.mainloop()
