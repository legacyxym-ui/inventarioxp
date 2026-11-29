"""
Pruebas automatizadas para la lógica de negocio del Inventario XP.
Fase 4A — RED (Ciclo TDD)
"""
from inventario import Inventario


def test_registrar_producto_con_diez_unidades():
    """
    Verifica que al registrar un producto 'Teclado' con 10 unidades iniciales,
    el sistema almacene correctamente las 10 unidades.
    """
    # 1. Arrange (Preparar)
    inventario = Inventario()

    # 2. Act (Actuar)
    inventario.agregar_producto("Teclado", 10)

    # 3. Assert (Afirmar el resultado esperado)
    assert inventario.obtener_stock("Teclado") == 10
