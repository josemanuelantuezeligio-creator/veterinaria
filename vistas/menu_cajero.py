from mi_gui.ventana import Ventana
from mi_gui.boton import Boton
from mi_gui.etiqueta import Etiqueta
from vistas.catalogo_cajero import abrir_catalogo_cajero
from vistas.venta_cajero import abrir_venta_cajero

# Menú principal para el rol de Cajero
def abrir_menu_cajero(padre=None, al_cerrar=None, usuario=None):
    v = Ventana("Menú Cajero", 420, 280, padre=padre)

    Etiqueta(v.root, f"Cajero: {usuario.username if usuario else ''}", 30, 20)
    Etiqueta(v.root, "Nombre de la Tienda", 30, 55)

    Boton(v.root, "Ventas", lambda: abrir_venta_cajero(padre=v.root), 110, 110)
    Boton(v.root, "Productos", lambda: abrir_catalogo_cajero(padre=v.root), 110, 155)

    def cerrar():
        v.root.destroy()
        if al_cerrar:
            al_cerrar()

    v.root.protocol("WM_DELETE_WINDOW", cerrar)