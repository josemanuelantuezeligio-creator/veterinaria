from __future__ import annotations
from dataclasses import dataclass
import hashlib
from typing import Dict, Optional


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


@dataclass
class Usuario:
    nombre: str
    apellidos: str
    username: str
    password_hash: str
    telefono: str
    correo: str
    direccion: str
    edad: int
    genero: str
    rol: str


# "BD" en memoria (solo cuando esté abierto)
_USUARIOS: Dict[str, Usuario] = {}

# Usuario admin por defecto
_USUARIOS["admin"] = Usuario(
    nombre="Admin",
    apellidos="Sistema",
    username="admin",
    password_hash=_hash_password("1234"),
    telefono="7351116132",
    correo="admin@local",
    direccion="",
    edad=0,
    genero="",
    rol="Administrador",
)


def existe_usuario(username: str) -> bool:
    return username in _USUARIOS


def crear_usuario(
    nombre: str,
    apellidos: str,
    username: str,
    password: str,
    telefono: str,
    correo: str,
    direccion: str,
    edad: int,
    genero: str,
    rol: str,
) -> None:
    username = username.strip()
    if not username:
        raise ValueError("El usuario no puede estar vacío.")
    if existe_usuario(username):
        raise ValueError("Ese nombre de usuario ya existe.")

    _USUARIOS[username] = Usuario(
        nombre=nombre.strip(),
        apellidos=apellidos.strip(),
        username=username,
        password_hash=_hash_password(password),
        telefono=telefono.strip(),
        correo=correo.strip(),
        direccion=direccion.strip(),
        edad=int(edad),
        genero=genero.strip(),
        rol=rol.strip(),
    )


def validar_login(username: str, password: str) -> Optional[Usuario]:
    username = username.strip()
    user = _USUARIOS.get(username)
    if not user:
        return None
    if user.password_hash != _hash_password(password):
        return None
    return user