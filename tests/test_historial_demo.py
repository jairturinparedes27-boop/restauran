"""Prueba del historial de ventas de demostración que carga una base nueva."""
import sqlite3

from database import GestorBaseDatos


def test_base_nueva_carga_el_historial_de_ventas(tmp_path):
    ruta = tmp_path / "restaurante.db"
    GestorBaseDatos(str(ruta))
    conexion = sqlite3.connect(ruta)
    try:
        cantidad, primera, ultima = conexion.execute(
            "SELECT COUNT(*), MIN(fecha), MAX(fecha) FROM ventas").fetchone()
        sin_detalle = conexion.execute(
            "SELECT COUNT(*) FROM ventas v WHERE NOT EXISTS "
            "(SELECT 1 FROM detalle_ventas d WHERE d.id_venta = v.id)").fetchone()[0]
    finally:
        conexion.close()
    assert cantidad == 1310
    assert primera.startswith("2026-07-15")
    assert ultima.startswith("2026-11-22")
    assert sin_detalle == 0


def test_el_historial_no_se_duplica_al_reabrir_la_base(tmp_path):
    ruta = tmp_path / "restaurante.db"
    GestorBaseDatos(str(ruta))
    GestorBaseDatos(str(ruta))
    conexion = sqlite3.connect(ruta)
    try:
        assert conexion.execute("SELECT COUNT(*) FROM ventas").fetchone()[0] == 1310
    finally:
        conexion.close()
