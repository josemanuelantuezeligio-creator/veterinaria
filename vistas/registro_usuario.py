from mi_gui.ventana import Ventana
from mi_gui.etiqueta import Etiqueta
from mi_gui.campo_texto import CampoTexto
from mi_gui.boton import Boton
from mi_gui.combo import Combo
from mi_gui.validador import Validador
from tkinter import messagebox
from datos.usuarios_memoria import crear_usuario

def abrir_registro_usuario(padre=None, al_cerrar=None):
    ventana = Ventana("Registro de Usuario", 450, 600, padre=padre)

    def cerrar_registro():
        try:
            ventana.root.destroy()
        finally:
            if al_cerrar:
                al_cerrar()

    ventana.root.protocol("WM_DELETE_WINDOW", cerrar_registro)

    Etiqueta(ventana.root, "Nombre:", 120, 20)
    nombre = CampoTexto(ventana.root, 120, 45)

    Etiqueta(ventana.root, "Apellidos:", 120, 75)
    apellidos = CampoTexto(ventana.root, 120, 100)

    Etiqueta(ventana.root, "Usuario:", 120, 130)
    usuario = CampoTexto(ventana.root, 120, 155)

    Etiqueta(ventana.root, "Contraseña:", 120, 185)
    password = CampoTexto(ventana.root, 120, 210, ocultar=True)

    Etiqueta(ventana.root, "Teléfono:", 120, 240)
    telefono = CampoTexto(ventana.root, 120, 265)

    Etiqueta(ventana.root, "Correo:", 120, 295)
    correo = CampoTexto(ventana.root, 120, 320)

    Etiqueta(ventana.root, "Dirección:", 120, 350)
    direccion = CampoTexto(ventana.root, 120, 375)

    Etiqueta(ventana.root, "Edad:", 120, 405)
    edad = CampoTexto(ventana.root, 120, 430)

    Etiqueta(ventana.root, "Género:", 120, 460)
    genero = Combo(ventana.root, ["Masculino", "Femenino"], 120, 485)

    Etiqueta(ventana.root, "Rol:", 120, 515)
    rol = Combo(ventana.root, ["Cajero", "Veterinario"], 120, 540)

    def registrar():
        if not Validador.solo_letras(nombre.obtener_texto()):
            messagebox.showerror("Error", "Nombre inválido. Solo debes usar letras")
            return

        if not Validador.solo_letras(apellidos.obtener_texto()):
            messagebox.showerror("Error", "Apellidos inválidos. Solo debes usar letras")
            return

        if not Validador.solo_numeros(telefono.obtener_texto()):
            messagebox.showerror("Error", "Teléfono inválido. Solo debes usar números")
            return

        if not Validador.validar_correo(correo.obtener_texto()):
            messagebox.showerror("Error", "Correo inválido")
            return

        if not Validador.validar_edad(edad.obtener_texto()):
            messagebox.showerror("Error", "Edad inválida. Solo debes usar números")
            return

        #Guardar la BD en la memoria
        try:
            crear_usuario(
                nombre=nombre.obtener_texto(),
                apellidos=apellidos.obtener_texto(),
                username=usuario.obtener_texto(),
                password=password.obtener_texto(),
                telefono=telefono.obtener_texto(),
                correo=correo.obtener_texto(),
                direccion=direccion.obtener_texto(),
                edad=int(edad.obtener_texto()),
                genero=genero.obtener_texto(),
                rol=rol.obtener_texto(),
        )
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return

        messagebox.showinfo("Correcto", "Usuario registrado correctamente")
        cerrar_registro()  # vuelve al login

    Boton(ventana.root, "Registrar", registrar, 120, 570)