from mi_gui.ventana import Ventana
from mi_gui.etiqueta import Etiqueta
from mi_gui.campo_texto import CampoTexto
from mi_gui.boton import Boton
from tkinter import messagebox
from mi_gui.imagen import Imagen
from mi_gui.link import Link
from vistas.registro_usuario import abrir_registro_usuario
from datos.usuarios_memoria import validar_login as validar_login_mem
from vistas.menu_cajero import abrir_menu_cajero


def iniciar_login():

    # Creación de ventana principal
    ventana = Ventana("Login Veterinaria", 400, 350)

    # Logo
    Imagen(ventana.root, "logo_veterinaria.png", 125, 10, 150, 100)

    # Componentes
    Etiqueta(ventana.root, "Usuario:", 100, 120)
    usuario = CampoTexto(ventana.root, 100, 150)

    Etiqueta(ventana.root, "Contraseña:", 100, 190)
    password = CampoTexto(ventana.root, 100, 220, ocultar=True)

    # Función botón login 
    def validar_login():
        u = usuario.obtener_texto()
        p = password.obtener_texto()

        user = validar_login_mem(u, p)
        if user:
            messagebox.showinfo("Acceso correcto", f"Bienvenido {user.username} ({user.rol})")
            if user.rol == "Cajero":
                ventana.root.withdraw()
                abrir_menu_cajero(
                padre=ventana.root,
                usuario=user,
                al_cerrar=lambda: ventana.root.deiconify()
                )
            # Abrir menú según rol
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    Boton(ventana.root, "Iniciar Sesión", validar_login, 100, 260)

    def abrir_registro_desde_login():
        ventana.root.withdraw()  
        abrir_registro_usuario(
            padre=ventana.root,
            al_cerrar=lambda: ventana.root.deiconify()  
        )

    Link(
        ventana.root,
        "Registrar un nuevo usuario",
        comando=abrir_registro_desde_login,
        y=315,
        color="#1e88e5",
        hover_color="#ff6f00"
    )

    # Iniciar app
    ventana.iniciar()
