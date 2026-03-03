import tkinter as tk
from tkinter import ttk, messagebox
from mi_gui.ventana import Ventana
from datos.productos_memoria import (
    listar_items, crear_o_sumar_stock, editar_item,
    desactivar_item, obtener_item, ajustar_stock
)

def abrir_catalogo_cajero(padre=None):
    v = Ventana("Catálogo (Productos/Servicios)", 820, 470, padre=padre)

    # ---------- Validaciones ----------
    def es_float(texto: str) -> bool:
        if texto == "":
            return True
        try:
            float(texto)
            return True
        except ValueError:
            return False

    def es_int(texto: str) -> bool:
        return texto.isdigit() or texto == ""

    vcmd_precio = (v.root.register(es_float), "%P")
    vcmd_stock = (v.root.register(es_int), "%P")

    # ---------- filtros ----------
    tk.Label(v.root, text="Buscar:", bg=v.root["bg"]).place(x=20, y=15)
    busqueda = tk.Entry(v.root)
    busqueda.place(x=80, y=15, width=220)

    tk.Label(v.root, text="Tipo:", bg=v.root["bg"]).place(x=320, y=15)
    tipo_filtro_var = tk.StringVar(value="Todos")
    tipo_filtro = ttk.Combobox(
        v.root, textvariable=tipo_filtro_var,
        values=["Todos", "Producto", "Servicio"], state="readonly"
    )
    tipo_filtro.place(x=360, y=15, width=140)

    # ---------- Tabla ----------
    cols = ("id", "tipo", "nombre", "precio", "stock")
    tree = ttk.Treeview(v.root, columns=cols, show="headings", height=12)
    for c in cols:
        tree.heading(c, text=c.upper())
    tree.place(x=20, y=50, width=780, height=250)

    seleccionado_id = {"id": None}

    def refrescar():
        filtro = busqueda.get().strip()
        tf = tipo_filtro_var.get()
        for row in tree.get_children():
            tree.delete(row)
        for it in listar_items(activos=True, filtro=filtro, tipo=tf):
            tree.insert("", tk.END, values=(it.id, it.tipo, it.nombre, f"{it.precio:.2f}", it.stock))

    def cargar_seleccion():
        sel = tree.selection()
        if not sel:
            return
        vals = tree.item(sel[0], "values")
        item_id = vals[0]
        it = obtener_item(item_id)
        if not it:
            return
        seleccionado_id["id"] = it.id
        tipo_var.set(it.tipo)
        nombre.delete(0, tk.END); nombre.insert(0, it.nombre)
        precio.delete(0, tk.END); precio.insert(0, str(it.precio))
        stock.delete(0, tk.END); stock.insert(0, str(it.stock))

    tree.bind("<<TreeviewSelect>>", lambda e: cargar_seleccion())

    # refrescar al escribir en búsqueda o cambiar tipo
    busqueda.bind("<KeyRelease>", lambda e: refrescar())
    tipo_filtro.bind("<<ComboboxSelected>>", lambda e: refrescar())

    # ---------- Formulario ----------
    y0 = 320
    tk.Label(v.root, text="Tipo:", bg=v.root["bg"]).place(x=20, y=y0)
    tipo_var = tk.StringVar(value="Producto")
    tipo = ttk.Combobox(v.root, textvariable=tipo_var, values=["Producto", "Servicio"], state="readonly")
    tipo.place(x=70, y=y0, width=120)

    tk.Label(v.root, text="Nombre:", bg=v.root["bg"]).place(x=210, y=y0)
    nombre = tk.Entry(v.root)
    nombre.place(x=270, y=y0, width=220)

    tk.Label(v.root, text="Precio:", bg=v.root["bg"]).place(x=510, y=y0)
    precio = tk.Entry(v.root, validate="key", validatecommand=vcmd_precio)
    precio.place(x=565, y=y0, width=90)

    tk.Label(v.root, text="Stock:", bg=v.root["bg"]).place(x=680, y=y0)
    stock = tk.Entry(v.root, validate="key", validatecommand=vcmd_stock)
    stock.place(x=730, y=y0, width=70)

    actualizar_precio_var = tk.BooleanVar(value=False)
    tk.Checkbutton(
        v.root,
        text="Si ya existe, actualizar precio",
        variable=actualizar_precio_var,
        bg=v.root["bg"]
    ).place(x=20, y=350)

    def limpiar():
        seleccionado_id["id"] = None
        tipo_var.set("Producto")
        nombre.delete(0, tk.END)
        precio.delete(0, tk.END)
        stock.delete(0, tk.END)

    def agregar_o_sumar():
        try:
            t = tipo_var.get()
            n = nombre.get()
            p = float(precio.get())
            s = int(stock.get() or "0")
            it = crear_o_sumar_stock(t, n, p, s, actualizar_precio=actualizar_precio_var.get())
            refrescar()
            limpiar()
            if t == "Producto":
                messagebox.showinfo("OK", f"Listo. Stock actual de '{it.nombre}': {it.stock}")
            else:
                messagebox.showinfo("OK", f"Servicio '{it.nombre}' agregado/actualizado.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def guardar_edicion():
        if not seleccionado_id["id"]:
            messagebox.showwarning("Atención", "Selecciona un item para editar.")
            return
        try:
            t = tipo_var.get()
            n = nombre.get()
            p = float(precio.get())
            s = int(stock.get() or "0")
            editar_item(seleccionado_id["id"], t, n, p, s)
            refrescar()
            limpiar()
            messagebox.showinfo("OK", "Cambios guardados.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def eliminar():
        if not seleccionado_id["id"]:
            messagebox.showwarning("Atención", "Selecciona un item para eliminar.")
            return
        if not messagebox.askyesno("Confirmar", "¿Desactivar este item del catálogo?"):
            return
        try:
            desactivar_item(seleccionado_id["id"])
            refrescar()
            limpiar()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ---------- Entradas y Salidas ----------
    tk.Label(v.root, text="Stock (+/-):", bg=v.root["bg"]).place(x=20, y=385)
    ajuste = tk.Entry(v.root, validate="key", validatecommand=vcmd_stock)
    ajuste.insert(0, "1")
    ajuste.place(x=150, y=385, width=60)

    def sumar_stock():
        if not seleccionado_id["id"]:
            messagebox.showwarning("Atención", "Selecciona un producto.")
            return
        try:
            delta = int(ajuste.get() or "0")
            if delta <= 0:
                raise ValueError("El ajuste debe ser mayor que 0.")
            ajustar_stock(seleccionado_id["id"], delta)
            refrescar()
            cargar_seleccion()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def restar_stock_merma():
        if not seleccionado_id["id"]:
            messagebox.showwarning("Atención", "Selecciona un producto.")
            return
        try:
            delta = int(ajuste.get() or "0")
            if delta <= 0:
                raise ValueError("El ajuste debe ser mayor que 0.")
            # aquí es merma/caducidad/daño: restamos
            ajustar_stock(seleccionado_id["id"], -delta)
            refrescar()
            cargar_seleccion()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ---------- Botones ----------
    tk.Button(v.root, text="Agregar", command=agregar_o_sumar)\
        .place(x=520, y=346, width=160, height=30)
    tk.Button(v.root, text="Guardar edición", command=guardar_edicion)\
        .place(x=690, y=346, width=110, height=30)
    tk.Button(v.root, text="Eliminar", command=eliminar)\
        .place(x=690, y=385, width=110, height=30)
    tk.Button(v.root, text="+ Entrada", command=sumar_stock)\
        .place(x=220, y=382, width=90, height=30)
    tk.Button(v.root, text="- Salida", command=restar_stock_merma)\
        .place(x=320, y=382, width=120, height=30)
    tk.Button(v.root, text="Limpiar", command=limpiar)\
        .place(x=520, y=385, width=160, height=30)

    refrescar()