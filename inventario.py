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

    def _normalizar_clave(self, nombre: str) -> str:
        """
        Normaliza el nombre del producto eliminando espacios y convirtiendo a minúsculas.
        """
        return nombre.strip().lower()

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
        Verifica la existencia del producto y retorna la clave normalizada.
        """
        clave = self._normalizar_clave(nombre)
        if clave not in self._productos:
            raise KeyError(f"El producto '{nombre}' no existe en el inventario.")
        return clave

    def agregar_producto(self, nombre: str, cantidad_inicial: int) -> None:
        """
        Registra un nuevo producto en el inventario con sus validaciones correspondientes.
        """
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")

        if not isinstance(cantidad_inicial, int) or isinstance(cantidad_inicial, bool):
            raise TypeError("La cantidad inicial debe ser un número entero.")

        if cantidad_inicial < 0:
            raise ValueError("La cantidad inicial no puede ser negativa.")

        clave = self._normalizar_clave(nombre)
        if clave in self._productos:
            raise ValueError(f"El producto '{nombre.strip()}' ya existe en el inventario.")

        self._productos[clave] = {
            "nombre": nombre.strip(),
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
        Determina el estado del producto según su stock:
        - 0 unidades: 'Agotado'
        - 1 a 4 unidades: 'Stock Bajo'
        - 5 o más unidades: 'Disponible'
        """
        stock = self.obtener_stock(nombre)
        if stock == 0:
            return "Agotado"
        if stock < 5:
            return "Stock Bajo"
        return "Disponible"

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
        coincidencias = []
        for clave, datos in self._productos.items():
            if termino_norm in clave:
                coincidencias.append({
                    "nombre": datos["nombre"],
                    "cantidad": datos["cantidad"],
                    "estado": self.obtener_estado_producto(datos["nombre"]),
                })
        return coincidencias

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
        return [
            {
                "nombre": datos["nombre"],
                "cantidad": datos["cantidad"],
                "estado": self.obtener_estado_producto(datos["nombre"]),
            }
            for datos in self._productos.values()
        ]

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
            if self.obtener_estado_producto(datos["nombre"]) == "Stock Bajo"
        )

