"""
Módulo de Persistencia de Datos — Inventario XP
Gestiona el almacenamiento y recuperación de inventario en archivos JSON
de forma desacoplada, segura y tolerante a fallos.
"""
import json
from pathlib import Path
from typing import Union
from inventario import Inventario

# Ruta por defecto del almacenamiento local
RUTA_POR_DEFECTO = Path("datos") / "inventario.json"


def guardar_inventario(ruta_archivo: Union[str, Path], inventario: Inventario) -> None:
    """
    Guarda los productos del inventario en un archivo JSON en disco.
    Crea automáticamente los directorios padre si todavía no existen.
    """
    ruta = Path(ruta_archivo)
    ruta.parent.mkdir(parents=True, exist_ok=True)

    lista_productos = [
        {
            "nombre": prod["nombre"],
            "cantidad": prod["cantidad"]
        }
        for prod in inventario.obtener_productos()
    ]

    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(lista_productos, f, indent=4, ensure_ascii=False)


def cargar_inventario(ruta_archivo: Union[str, Path]) -> Inventario:
    """
    Carga y valida los productos desde un archivo JSON.
    - Si el archivo no existe, retorna una instancia de Inventario vacía sin fallar.
    - Si el archivo contiene JSON inválido o estructura corrupta, lanza ValueError descriptivo
      y conserva el archivo original intacto sin sobrescribirlo.
    """
    ruta = Path(ruta_archivo)
    inventario = Inventario()

    if not ruta.exists():
        return inventario

    try:
        contenido = ruta.read_text(encoding="utf-8")
        if not contenido.strip():
            return inventario
        datos = json.loads(contenido)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"El archivo '{ruta.name}' está dañado o no tiene formato JSON válido: {exc}"
        ) from exc

    if not isinstance(datos, list):
        raise ValueError(
            f"El archivo '{ruta.name}' tiene una estructura de datos inválida (se esperaba una lista de productos)."
        )

    for elemento in datos:
        if not isinstance(elemento, dict) or "nombre" not in elemento or "cantidad" not in elemento:
            raise ValueError(
                f"El archivo '{ruta.name}' contiene elementos con estructura de datos inválida."
            )

        nombre = elemento["nombre"]
        cantidad = elemento["cantidad"]

        try:
            inventario.agregar_producto(nombre, cantidad)
        except (ValueError, TypeError) as exc:
            raise ValueError(
                f"Datos inválidos en el archivo '{ruta.name}' para el producto '{nombre}': {exc}"
            ) from exc

    return inventario
