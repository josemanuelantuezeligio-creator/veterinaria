import tkinter as tk
from tkinter import ttk, messagebox
from mi_gui.ventana import Ventana
from datos.productos_memoria import listar_items, obtener_item

def abrir_venta_cajero(padre=None):
    v = Ventana("Nueva Venta", 860, 480, padre=padre)

    # Tabla catálogo
    cols = ("id", "tipo", "nombre", "precio", "stock")
    cat = ttk.Treeview(v.root, columns=cols, show="headings", height=10)
    for c in cols:
        cat.heading(c, text=c.upper())
    cat.place(x=20, y=20, width=400, height=260)

    # Tabla carrito
    cols2 = ("id", "nombre", "precio", "cant", "subtotal")
    car = ttk.Treeview(v.root, columns=cols2, show="headings", height=10)
    for c in cols2:
        car.heading(c, text=c.upper())
    car.place(x=440, y=20, width=400, height=260)

    carrito = {}  # item_id -> cantidad

    total_var = tk.StringVar(value="0.00")

    tk.Label(v.root, text="Cantidad:", bg=v.root["bg"]).place(x=20, y=295)
    cantidad = tk.Entry(v.root)
    cantidad.insert(0, "1")
    cantidad.place(x=90, y=295, width=60)

    tk.Label(v.root, text="TOTAL:", bg=v.root["bg"], font=("Arial", 14, "bold")).place(x=440, y=300)
    tk.Label(v.root, textvariable=total_var, bg=v.root["bg"], font=("Arial", 14, "bold")).place(x=520, y=300)

    def refrescar_catalogo():
        for r in cat.get_children():
            cat.delete(r)
        for it in listar_items(activos=True):
            cat.insert("", tk.END, values=(it.id, it.tipo, it.nombre, f"{it.precio:.2f}", it.stock))

    def refrescar_carrito():
        for r in car.get_children():
            car.delete(r)
        total = 0.0
        for item_id, cant in carrito.items():
            it = obtener_item(item_id)
            if not it:
                continue
            subtotal = it.precio * cant
            total += subtotal
            car.insert("", tk.END, values=(it.id, it.nombre, f"{it.precio:.2f}", cant, f"{subtotal:.2f}"))
        total_var.set(f"{total:.2f}")

    def agregar():
        sel = cat.selection()
        if not sel:
            messagebox.showwarning("Atención", "Selecciona un producto/servicio.")
            return
        item_id = cat.item(sel[0], "values")[0]
        it = obtener_item(item_id)
        if not it:
            return

        try:
            cant = int(cantidad.get())
            if cant <= 0:
                raise ValueError()
        except Exception:
            messagebox.showerror("Error", "Cantidad inválida.")
            return

        if it.tipo == "Producto" and cant > it.stock:
            messagebox.showerror("Error", "No hay suficiente stock.")
            return

        carrito[item_id] = carrito.get(item_id, 0) + cant
        refrescar_carrito()

    def quitar():
        sel = car.selection()
        if not sel:
            messagebox.showwarning("Atención", "Selecciona un item del carrito.")
            return
        item_id = car.item(sel[0], "values")[0]
        carrito.pop(item_id, None)
        refrescar_carrito()

    def finalizar():
        if not carrito:
            messagebox.showwarning("Atención", "El carrito está vacío.")
            return

        # Por ahora solo confirmamos; después se agrega la función de descontar stock y generar ticket.
        messagebox.showinfo("Venta", f"Venta realizada. Total: ${total_var.get()}")
        carrito.clear()
        refrescar_carrito()

    tk.Button(v.root, text="Agregar al carrito →", command=agregar).place(x=170, y=292, width=160, height=30)
    tk.Button(v.root, text="Quitar del carrito", command=quitar).place(x=440, y=340, width=150, height=30)
    tk.Button(v.root, text="Finalizar venta", command=finalizar).place(x=690, y=340, width=150, height=30)

    refrescar_catalogo()
    refrescar_carrito()