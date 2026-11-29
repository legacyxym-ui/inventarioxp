"""
Pruebas automatizadas para la lógica de negocio del Inventario XP.
Fase 4C — TDD y Refactorización
"""
import pytest
from inventario import Inventario


def test_registrar_producto_con_diez_unidades():
    """Verifica que el registro básico almacene el stock correcto."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    assert inventario.obtener_stock("Teclado") == 10


def test_aumentar_existencias():
    """Verifica que registrar una entrada incremente el stock."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    inventario.registrar_entrada("Teclado", 5)
    assert inventario.obtener_stock("Teclado") == 15


def test_disminuir_existencias():
    """Verifica que registrar una salida descuente el stock correctamente."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    inventario.registrar_salida("Teclado", 3)
    assert inventario.obtener_stock("Teclado") == 7


def test_rechazar_entradas_negativas():
    """Verifica que no se permitan entradas con cantidades negativas."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    with pytest.raises(ValueError):
        inventario.registrar_entrada("Teclado", -5)


def test_rechazar_salidas_negativas():
    """Verifica que no se permitan salidas con cantidades negativas."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    with pytest.raises(ValueError):
        inventario.registrar_salida("Teclado", -2)


def test_rechazar_movimientos_cero():
    """Verifica que no se permitan entradas ni salidas de 0 unidades."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    with pytest.raises(ValueError):
        inventario.registrar_entrada("Teclado", 0)
    with pytest.raises(ValueError):
        inventario.registrar_salida("Teclado", 0)


def test_rechazar_cantidades_decimales():
    """Verifica que cantidades decimales sean rechazadas con TypeError."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    with pytest.raises(TypeError):
        inventario.registrar_entrada("Teclado", 5.5)  # type: ignore
    with pytest.raises(TypeError):
        inventario.registrar_salida("Teclado", 2.5)  # type: ignore


def test_rechazar_salida_superior_al_stock():
    """Verifica que no se pueda retirar más del stock disponible y no se altere el inventario."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    with pytest.raises(ValueError):
        inventario.registrar_salida("Teclado", 15)
    assert inventario.obtener_stock("Teclado") == 10


def test_rechazar_operacion_producto_inexistente():
    """Verifica que operaciones sobre productos inexistentes lancen KeyError."""
    inventario = Inventario()
    with pytest.raises(KeyError):
        inventario.registrar_entrada("Monitor", 5)
    with pytest.raises(KeyError):
        inventario.registrar_salida("Monitor", 2)


def test_registrar_producto_con_cero_unidades():
    """Verifica que sea válido registrar un producto con stock 0."""
    inventario = Inventario()
    inventario.agregar_producto("Cable", 0)
    assert inventario.obtener_stock("Cable") == 0


def test_rechazar_nombre_vacio():
    """Verifica que no se admitan nombres vacíos o solo con espacios."""
    inventario = Inventario()
    with pytest.raises(ValueError):
        inventario.agregar_producto("", 10)
    with pytest.raises(ValueError):
        inventario.agregar_producto("   ", 10)


def test_rechazar_producto_duplicado():
    """Verifica que no se permitan productos repetidos sin importar mayúsculas."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    with pytest.raises(ValueError):
        inventario.agregar_producto("teclado", 5)
    with pytest.raises(ValueError):
        inventario.agregar_producto("TECLADO", 3)


def test_rechazar_cantidad_inicial_negativa():
    """Verifica que no se permita registrar un producto con stock inicial menor a cero."""
    inventario = Inventario()
    with pytest.raises(ValueError):
        inventario.agregar_producto("Mouse", -1)


@pytest.mark.parametrize(
    "stock,estado_esperado",
    [
        (0, "Agotado"),
        (1, "Stock Bajo"),
        (4, "Stock Bajo"),
        (5, "Disponible"),
        (10, "Disponible"),
    ],
)
def test_determinar_estado_producto(stock: int, estado_esperado: str):
    """Verifica la detección automática del estado de stock (Agotado, Stock Bajo, Disponible)."""
    inventario = Inventario()
    inventario.agregar_producto("Item", stock)
    assert inventario.obtener_estado_producto("Item") == estado_esperado


def test_buscar_productos_por_nombre():
    """Verifica que la búsqueda filtre correctamente productos que coincidan parcialmente."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado Mecanico", 10)
    inventario.agregar_producto("Teclado Membrana", 5)
    inventario.agregar_producto("Mouse Gamer", 8)

    resultados = inventario.buscar_productos("Teclado")
    nombres = [p["nombre"] for p in resultados]
    assert len(resultados) == 2
    assert "Teclado Mecanico" in nombres
    assert "Teclado Membrana" in nombres
    assert "Mouse Gamer" not in nombres


def test_buscar_productos_case_insensitive():
    """Verifica que la búsqueda no distinga mayúsculas ni minúsculas."""
    inventario = Inventario()
    inventario.agregar_producto("Monitor Curvo", 4)

    resultados = inventario.buscar_productos("monitor")
    assert len(resultados) == 1
    assert resultados[0]["nombre"] == "Monitor Curvo"

    resultados_mayus = inventario.buscar_productos("CURVO")
    assert len(resultados_mayus) == 1
    assert resultados_mayus[0]["nombre"] == "Monitor Curvo"


def test_eliminar_producto_existente():
    """Verifica la eliminación correcta de un producto del inventario."""
    inventario = Inventario()
    inventario.agregar_producto("Webcam", 6)
    assert inventario.obtener_stock("Webcam") == 6

    resultado = inventario.eliminar_producto("Webcam")
    assert resultado is True
    assert inventario.obtener_stock("Webcam") == 0

    with pytest.raises(KeyError):
        inventario.registrar_entrada("Webcam", 2)


def test_rechazar_eliminar_producto_inexistente():
    """Verifica que intentar eliminar un producto inexistente lance KeyError."""
    inventario = Inventario()
    with pytest.raises(KeyError):
        inventario.eliminar_producto("NoExiste")


def test_calcular_indicadores_inventario():
    """Verifica el cálculo de total de productos, total de unidades y stock bajo."""
    inventario = Inventario()
    assert inventario.total_productos() == 0
    assert inventario.total_unidades() == 0
    assert inventario.total_stock_bajo() == 0

    inventario.agregar_producto("Teclado", 10)  # Disponible
    inventario.agregar_producto("Mouse", 2)     # Stock bajo
    inventario.agregar_producto("Monitor", 0)   # Agotado

    assert inventario.total_productos() == 3
    assert inventario.total_unidades() == 12
    assert inventario.total_stock_bajo() == 1


def test_obtener_todos_los_productos():
    """Verifica que se liste la totalidad de productos con sus detalles."""
    inventario = Inventario()
    inventario.agregar_producto("Teclado", 10)
    inventario.agregar_producto("Mouse", 3)

    productos = inventario.obtener_productos()
    assert len(productos) == 2
    nombres = [p["nombre"] for p in productos]
    assert "Teclado" in nombres
    assert "Mouse" in nombres
    for prod in productos:
        assert "nombre" in prod
        assert "cantidad" in prod
        assert "estado" in prod




