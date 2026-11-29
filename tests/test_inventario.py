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

