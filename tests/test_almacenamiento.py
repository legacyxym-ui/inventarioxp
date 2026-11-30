"""
Pruebas automatizadas para el módulo de persistencia JSON (almacenamiento.py).
Fase 7 — Persistencia de datos y pruebas aisladas con tmp_path.
"""
from pathlib import Path
import pytest
from inventario import Inventario
from almacenamiento import guardar_inventario, cargar_inventario


def test_guardar_y_recuperar_inventario_exitoso(tmp_path: Path):
    """Verifica que los productos se guarden en JSON y se recuperen intactos."""
    archivo_json = tmp_path / "inventario_test.json"
    inventario_original = Inventario()
    inventario_original.agregar_producto("Teclado", 10)
    inventario_original.agregar_producto("Mouse", 25)

    guardar_inventario(archivo_json, inventario_original)

    assert archivo_json.exists()
    inventario_recuperado = cargar_inventario(archivo_json)

    assert inventario_recuperado.total_productos() == 2
    assert inventario_recuperado.obtener_stock("Teclado") == 10
    assert inventario_recuperado.obtener_stock("Mouse") == 25


def test_cargar_archivo_inexistente_retorna_inventario_vacio(tmp_path: Path):
    """Verifica que si el archivo no existe, retorne un inventario vacío sin fallar."""
    archivo_inexistente = tmp_path / "no_existe.json"
    inventario = cargar_inventario(archivo_inexistente)

    assert isinstance(inventario, Inventario)
    assert inventario.total_productos() == 0


def test_cargar_archivo_danado_lanza_error_y_conserva_archivo(tmp_path: Path):
    """Verifica que un JSON corrupto lance ValueError y conserve el archivo intacto en disco."""
    archivo_danado = tmp_path / "corrupto.json"
    contenido_corrupto = '{"producto": "Teclado", cantidad: INVALID_JSON...}'
    archivo_danado.write_text(contenido_corrupto, encoding="utf-8")

    with pytest.raises(ValueError, match="dañado|inválido|formato"):
        cargar_inventario(archivo_danado)

    # El archivo original NO debe ser borrado ni sobrescrito
    assert archivo_danado.exists()
    assert archivo_danado.read_text(encoding="utf-8") == contenido_corrupto


def test_cargar_estructura_invalida_lanza_error(tmp_path: Path):
    """Verifica que datos JSON con estructura no reconocida lancen ValueError."""
    archivo_invalido = tmp_path / "estructura_invalida.json"
    archivo_invalido.write_text('["esto no es un diccionario de productos", 123]', encoding="utf-8")

    with pytest.raises(ValueError, match="estructura|formato"):
        cargar_inventario(archivo_invalido)


def test_guardar_crea_directorio_padre_si_no_existe(tmp_path: Path):
    """Verifica que guardar_inventario cree carpetas intermedias automáticamente."""
    archivo_anidado = tmp_path / "subcarpeta" / "datos" / "inventario.json"
    inventario = Inventario()
    inventario.agregar_producto("Monitor", 3)

    guardar_inventario(archivo_anidado, inventario)

    assert archivo_anidado.exists()
    recuperado = cargar_inventario(archivo_anidado)
    assert recuperado.obtener_stock("Monitor") == 3
