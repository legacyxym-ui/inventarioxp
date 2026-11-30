"""
Modulo de logica de negocio
Metodologia: Extreme programming
"""

class Inventario:
    """
    Gestiona el inventario y las reglas de negocio sobre productos y existencias.
    Implementado bajo principios de diseño simple y Extreme Programming.
    """

    # Constantes de negocio (Eliminación de cadenas y números mágicos)
    UMBRAL_STOCK_BAJO: int = 5
    ESTADO_AGOTADO: str = "Agotado"
    ESTADO_STOCK_BAJO: str = "Stock Bajo"
    ESTADO_DISPONIBLE: str = "Disponible"

    def __init__(self) -> None:
        self._productos: dict[str, dict] = {}

    def _normalizar_clave(self, nombre: str) -> str:
        """
        Normaliza el nombre del producto eliminando espacios y convirtiendo a minúsculas.
        """
        return nombre.strip().lower()

    def _validar_y_limpiar_nombre(self, nombre: str) -> str:
        """
        Valida que el nombre sea una cadena de texto no vacía y retorna su versión limpia.
        """
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        return nombre.strip()

    def _validar_cantidad_positiva(self, cantidad: int, nombre_operacion: str = "movimiento") -> None:
        """
        Centraliza la validación de cantidades enteras estrictamente positivas.
        """
        if not isinstance(cantidad, int) or isinstance(cantidad, bool):
            raise TypeError(f"La cantidad de {nombre_operacion} debe ser un número entero.")
        if cantidad <= 0:
            raise ValueError(f"La cantidad de {nombre_operacion} debe ser un número entero mayor a cero.")

    def _obtener_clave_existente(self, nombre: str) -> str:
        """
        Verifica la existencia del producto y retorna su clave normalizada.
        """
        clave = self._normalizar_clave(nombre)
        if clave not in self._productos:
            raise KeyError(f"El producto '{nombre}' no existe en el inventario.")
        return clave

    def _formatear_producto(self, datos: dict) -> dict:
        """
        Genera la representación estructurada de un producto con su estado calculado.
        Centraliza la estructura retornada por consultas y búsquedas (DRY).
        """
        return {
            "nombre": datos["nombre"],
            "cantidad": datos["cantidad"],
            "estado": self.obtener_estado_producto(datos["nombre"]),
        }

    def agregar_producto(self, nombre: str, cantidad_inicial: int) -> None:
        """
        Registra un nuevo producto en el inventario con sus validaciones correspondientes.
        """
        nombre_limpio = self._validar_y_limpiar_nombre(nombre)

        if not isinstance(cantidad_inicial, int) or isinstance(cantidad_inicial, bool):
            raise TypeError("La cantidad inicial debe ser un número entero.")

        if cantidad_inicial < 0:
            raise ValueError("La cantidad inicial no puede ser negativa.")

        clave = self._normalizar_clave(nombre_limpio)
        if clave in self._productos:
            raise ValueError(f"El producto '{nombre_limpio}' ya existe en el inventario.")

        self._productos[clave] = {
            "nombre": nombre_limpio,
            "cantidad": cantidad_inicial,
        }

    def obtener_stock(self, nombre: str) -> int:
        """
        Retorna el stock actual de un producto.
        """
        clave = self._normalizar_clave(nombre)
        if clave in self._productos:
            return self._productos[clave]["cantidad"]
        return 0

    def obtener_estado_producto(self, nombre: str) -> str:
        """
        Determina el estado del producto según su stock disponible:
        - 0 unidades: ESTADO_AGOTADO
        - Menos de UMBRAL_STOCK_BAJO (1 a 4): ESTADO_STOCK_BAJO
        - UMBRAL_STOCK_BAJO o más (5+): ESTADO_DISPONIBLE
        """
        stock = self.obtener_stock(nombre)
        if stock == 0:
            return self.ESTADO_AGOTADO
        if stock < self.UMBRAL_STOCK_BAJO:
            return self.ESTADO_STOCK_BAJO
        return self.ESTADO_DISPONIBLE

    def registrar_entrada(self, nombre: str, cantidad: int) -> None:
        """
        Incrementa las existencias de un producto existente.
        """
        self._validar_cantidad_positiva(cantidad, "entrada")
        clave = self._obtener_clave_existente(nombre)
        self._productos[clave]["cantidad"] += cantidad

    def registrar_salida(self, nombre: str, cantidad: int) -> None:
        """
        Descuenta unidades de un producto si hay existencias disponibles.
        """
        self._validar_cantidad_positiva(cantidad, "salida")
        clave = self._obtener_clave_existente(nombre)

        stock_actual = self._productos[clave]["cantidad"]
        if cantidad > stock_actual:
            raise ValueError(
                f"Stock insuficiente para '{nombre}'. Disponible: {stock_actual}, Solicitado: {cantidad}."
            )

        self._productos[clave]["cantidad"] -= cantidad

    def buscar_productos(self, termino: str) -> list[dict]:
        """
        Busca productos cuyo nombre contenga el término de búsqueda
        (búsqueda insensible a mayúsculas y minúsculas).
        """
        termino_norm = termino.strip().lower()
        return [
            self._formatear_producto(datos)
            for clave, datos in self._productos.items()
            if termino_norm in clave
        ]

    def eliminar_producto(self, nombre: str) -> bool:
        """
        Elimina un producto existente del inventario.
        Lanza KeyError si el producto no existe.
        """
        clave = self._obtener_clave_existente(nombre)
        del self._productos[clave]
        return True

    def obtener_productos(self) -> list[dict]:
        """
        Retorna la lista completa de productos registrados con su stock y estado.
        """
        return [self._formatear_producto(datos) for datos in self._productos.values()]

    def total_productos(self) -> int:
        """
        Retorna la cantidad de productos distintos registrados en el inventario.
        """
        return len(self._productos)

    def total_unidades(self) -> int:
        """
        Retorna la suma acumulada de existencias disponibles de todos los productos.
        """
        return sum(datos["cantidad"] for datos in self._productos.values())

    def total_stock_bajo(self) -> int:
        """
        Retorna la cantidad de productos que presentan alerta de stock bajo.
        """
        return sum(
            1
            for datos in self._productos.values()
            if self.obtener_estado_producto(datos["nombre"]) == self.ESTADO_STOCK_BAJO
        )

