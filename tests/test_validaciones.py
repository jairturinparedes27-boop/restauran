"""Pruebas de validaciones.py (documentos y teléfonos)."""
import pytest

from validaciones import documento_valido, dni_valido, ruc_valido, telefono_valido


@pytest.mark.parametrize("texto,esperado", [
    ("12345678", True), ("1234567", False), ("123456789", False), ("", False), ("1234567a", False), ("１２３４５６７８", False)])
def test_dni(texto, esperado):
    assert dni_valido(texto) is esperado


@pytest.mark.parametrize("texto,esperado", [
    ("20123456789", True), ("10456789012", True), ("30123456789", False), ("2012345678", False), ("201234567890", False), ("2012345678x", False)])
def test_ruc(texto, esperado):
    assert ruc_valido(texto) is esperado


def test_documento_acepta_dni_o_ruc():
    assert documento_valido("12345678") and documento_valido("20123456789")
    assert not documento_valido("123456789")


@pytest.mark.parametrize("texto,esperado", [
    ("", True), ("987654321", True), ("87654321", False), ("887654321", False), ("9876543210", False), ("98765432a", False)])
def test_telefono(texto, esperado):
    assert telefono_valido(texto) is esperado
