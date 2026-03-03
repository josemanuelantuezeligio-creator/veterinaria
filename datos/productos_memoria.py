from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List, Optional
import uuid

@dataclass
class ItemCatalogo:
    id: str
    tipo: str          # "Producto" o "Servicio"
    nombre: str
    precio: float
    stock: int         # para Servicio será siempre 0
    activo: bool = True

_ITEMS: Dict[str, ItemCatalogo] = {}

def _key(tipo: str, nombre: str) -> str:
    # clave lógica para evitar duplicados (sin importar mayúsculas/espacios)
    return f"{tipo.strip().lower()}::{nombre.strip().lower()}"

def listar_items(activos: bool = True, filtro: str = "", tipo: str = "Todos") -> List[ItemCatalogo]:
    items = list(_ITEMS.values())
    if activos:
        items = [i for i in items if i.activo]

    filtro = (filtro or "").strip().lower()
    if tipo != "Todos":
        items = [i for i in items if i.tipo == tipo]
    if filtro:
        items = [i for i in items if filtro in i.nombre.lower()]

    return sorted(items, key=lambda x: (x.tipo, x.nombre.lower()))

def obtener_item(item_id: str) -> Optional[ItemCatalogo]:
    return _ITEMS.get(item_id)

def buscar_por_clave(tipo: str, nombre: str) -> Optional[ItemCatalogo]:
    k = _key(tipo, nombre)
    for it in _ITEMS.values():
        if it.activo and _key(it.tipo, it.nombre) == k:
            return it
    return None

def crear_o_sumar_stock(tipo: str, nombre: str, precio: float, stock: int, actualizar_precio: bool = False) -> ItemCatalogo:
    """
    Si el item ya existe (mismo tipo+nombre), suma stock.
    Si no existe, crea uno nuevo.
    En Servicios, stock siempre es 0.
    """
    tipo = tipo.strip()
    nombre = nombre.strip()
    if not nombre:
        raise ValueError("El nombre no puede estar vacío.")
    if precio <= 0:
        raise ValueError("El precio debe ser mayor que 0.")
    if tipo not in ("Producto", "Servicio"):
        raise ValueError("Tipo inválido.")
    if tipo == "Producto" and stock <= 0:
        raise ValueError("Stock debe ser mayor que 0 para agregar.")
    if tipo == "Servicio":
        stock = 0

    existente = buscar_por_clave(tipo, nombre)
    if existente:
        # sumar stock
        if tipo == "Producto":
            existente.stock += int(stock)
        # opción: actualizar precio si es diferente y se indica
        if actualizar_precio and float(precio) != existente.precio:
            existente.precio = float(precio)
        return existente

    # crear
    item = ItemCatalogo(
        id=str(uuid.uuid4())[:8],
        tipo=tipo,
        nombre=nombre,
        precio=float(precio),
        stock=int(stock),
    )
    _ITEMS[item.id] = item
    return item

def editar_item(item_id: str, tipo: str, nombre: str, precio: float, stock: int) -> None:
    item = _ITEMS.get(item_id)
    if not item:
        raise ValueError("Item no encontrado.")

    tipo = tipo.strip()
    nombre = nombre.strip()

    if not nombre:
        raise ValueError("El nombre no puede estar vacío.")
    if precio <= 0:
        raise ValueError("El precio debe ser mayor que 0.")
    if tipo not in ("Producto", "Servicio"):
        raise ValueError("Tipo inválido.")
    if tipo == "Producto" and stock < 0:
        raise ValueError("El stock no puede ser negativo.")
    if tipo == "Servicio":
        stock = 0

    # Evitar duplicar por renombre (si cambias a un nombre que ya existe)
    existente = buscar_por_clave(tipo, nombre)
    if existente and existente.id != item_id:
        raise ValueError("Ya existe un producto/servicio con ese nombre y tipo.")

    item.tipo = tipo
    item.nombre = nombre
    item.precio = float(precio)
    item.stock = int(stock)

def ajustar_stock(item_id: str, delta: int) -> None:
    item = _ITEMS.get(item_id)
    if not item:
        raise ValueError("Item no encontrado.")
    if item.tipo != "Producto":
        raise ValueError("Solo los productos manejan stock.")

    nuevo = item.stock + int(delta)
    if nuevo < 0:
        raise ValueError("No puedes dejar el stock en negativo.")
    item.stock = nuevo

def desactivar_item(item_id: str) -> None:
    item = _ITEMS.get(item_id)
    if not item:
        raise ValueError("Item no encontrado.")
    item.activo = False