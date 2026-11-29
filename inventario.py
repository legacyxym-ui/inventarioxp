"""
Modulo de logica de negocio
Metodologia: Extreme programming
"""

class Inventario:
    """
    Gestiona el inventario y las reglas de negocio sobre productos y existencias.
    """

    def __init__(self) -> None:
        self._productos: dict[str, dict] = {}

    def agregar_producto(self, nombre: str, cantidad_inicial: int) -> None:
        """
        Registra un nuevo producto en el inventario.
        (Pendiente de implementación para ciclo TDD)
        """
        pass

    def obtener_stock(self, nombre: str) -> int:
        """
        Retorna el stock actual de un producto.
        """
        return 0